import hmac
import logging
import secrets
from datetime import timedelta

from odoo import api, fields, models

from .armc_tools import ascii_digits

_logger = logging.getLogger(__name__)

TTL_MINUTES = 5
MAX_ATTEMPTS = 5
MAX_SENDS_PER_HOUR = 5


class ArmcOtp(models.Model):
    """One-time codes sent to a mobile number (booking and «تابع طلبك»).

    The code is kept only until it is used or expires (a cron wipes old rows), and no user group
    has access to this model: it is read and written with sudo by the website controllers only.
    """
    _name = 'armc.otp'
    _description = 'ARMC one-time code'
    _order = 'id desc'

    phone = fields.Char(required=True, index=True)  # +9665XXXXXXXX
    purpose = fields.Selection([('booking', 'طلب استشارة'), ('track', 'تابع طلبك')], required=True)
    code = fields.Char(required=True)
    expires_at = fields.Datetime(required=True)
    attempts = fields.Integer(default=0)
    used = fields.Boolean(default=False)

    @api.model
    def issue(self, raw_phone, purpose):
        """Create and send a code. Returns (ok, error_message)."""
        tools = self.env['armc.tools']
        _local, e164 = tools.normalize_phone(raw_phone)
        if not e164:
            return False, 'أدخل رقم جوال صحيحًا بصيغة 05xxxxxxxx'
        hour_ago = fields.Datetime.now() - timedelta(hours=1)
        if self.sudo().search_count([('phone', '=', e164), ('create_date', '>=', hour_ago)]) >= MAX_SENDS_PER_HOUR:
            return False, 'تجاوزت عدد المحاولات المسموح. حاول بعد ساعة.'
        code = f'{secrets.randbelow(10000):04d}'
        otp = self.sudo().create({
            'phone': e164, 'purpose': purpose, 'code': code,
            'expires_at': fields.Datetime.now() + timedelta(minutes=TTL_MINUTES),
        })
        if not otp._deliver():
            return False, 'تعذّر إرسال رمز التحقق الآن. حاول مرة أخرى بعد قليل.'
        return True, ''

    def _deliver(self):
        self.ensure_one()
        tools = self.env['armc.tools']
        if tools.get_param('otp_debug') in ('1', 'True', 'true'):
            # Staging/testing only: the code is written to the server log instead of being sent.
            _logger.warning('ARMC OTP (debug) for %s: %s', self.phone, self.code)
            return True
        channel = tools.get_param('otp_channel', 'whatsapp')
        if channel == 'whatsapp' and tools.send_whatsapp(self, tools.get_param('wa_otp_template', 'armc_otp')):
            return True
        body = f'رمز التحقق الخاص بك في أفكار الريادة: {self.code}\nصالح لمدة {TTL_MINUTES} دقائق. لا تشاركه مع أحد.'
        return tools.send_sms(self.phone, body)

    @api.model
    def check(self, raw_phone, purpose, code):
        """Validate a code. Returns (ok, error_message)."""
        tools = self.env['armc.tools']
        _local, e164 = tools.normalize_phone(raw_phone)
        code = ascii_digits(code).strip()
        if not e164 or not code:
            return False, 'رمز التحقق غير صحيح.'
        otp = self.sudo().search([('phone', '=', e164), ('purpose', '=', purpose), ('used', '=', False)], limit=1)
        if not otp or otp.expires_at < fields.Datetime.now():
            return False, 'انتهت صلاحية الرمز. اطلب رمزًا جديدًا.'
        if otp.attempts >= MAX_ATTEMPTS:
            return False, 'تجاوزت عدد المحاولات. اطلب رمزًا جديدًا.'
        if not hmac.compare_digest(otp.code, code):
            otp.attempts += 1
            return False, 'رمز التحقق غير صحيح.'
        otp.write({'used': True, 'code': '----'})
        return True, ''

    @api.autovacuum
    def _gc_old_codes(self):
        self.sudo().search([('create_date', '<', fields.Datetime.now() - timedelta(days=1))]).unlink()
