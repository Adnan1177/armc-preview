import logging
import re

from odoo import api, models

_logger = logging.getLogger(__name__)

PARAM = 'armc_website.'

# Arabic-Indic (٠-٩) and Persian (۰-۹) digits -> 0-9, so «٠٥٥» and «055» are the same number.
DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')


def ascii_digits(value):
    return (value or '').translate(DIGITS)

# Exceptions shown in «تابع طلبك» (key -> Arabic title). Messages are the client's approved texts.
EXCEPTIONS = {
    'unpaid': 'لم يكتمل الدفع',
    'info': 'بحاجة إلى معلومات إضافية',
    'resched': 'تم تأجيل الموعد',
    'cancel': 'تم إلغاء الطلب',
}

SERVICES = {
    'm': 'الاستشارات الإدارية',
    'l': 'الخدمات القانونية',
    'a': 'الخدمات المالية والضريبية',
}

METHODS = {
    'phone': 'اتصال هاتفي',
    'video': 'اتصال مرئي',
    'office': 'حضوري',
}


class ArmcTools(models.AbstractModel):
    _name = 'armc.tools'
    _description = 'ARMC helpers'

    # ------------------------------------------------------------------ settings
    @api.model
    def get_param(self, key, default=''):
        return self.env['ir.config_parameter'].sudo().get_param(PARAM + key, default)

    @api.model
    def set_param(self, key, value):
        self.env['ir.config_parameter'].sudo().set_param(PARAM + key, value)

    # ------------------------------------------------------------------ phones
    @api.model
    def normalize_phone(self, raw):
        """Return (local, e164) for a Saudi mobile, e.g. ('0551234567', '+966551234567'), or (False, False)."""
        digits = re.sub(r'[^0-9]', '', ascii_digits(raw))
        if digits.startswith('00966'):
            digits = digits[5:]
        elif digits.startswith('966'):
            digits = digits[3:]
        if digits.startswith('5') and len(digits) == 9:
            digits = '0' + digits
        if not re.fullmatch(r'05\d{8}', digits):
            return False, False
        return digits, '+966' + digits[1:]

    @api.model
    def phone_domain(self, field, raw):
        """Domain matching a phone stored in any common format (05.., +9665.., 9665..)."""
        local, e164 = self.normalize_phone(raw)
        if not local:
            return [('id', '=', 0)]
        tail = local[1:]  # 5XXXXXXXX
        return [(field, 'like', '%' + tail[:2] + '%' + tail[-4:])]

    @api.model
    def same_phone(self, a, b):
        return bool(a and b) and self.normalize_phone(a)[1] == self.normalize_phone(b)[1]

    # ------------------------------------------------------------------ notifications
    @api.model
    def send_sms(self, e164, body):
        """Send a plain SMS through Odoo's SMS service (IAP credits or the configured provider)."""
        try:
            sms = self.env['sms.sms'].sudo().create({'number': e164, 'body': body})
            sms.send(raise_exception=False)
            return True
        except Exception:  # noqa: BLE001 — never break the customer flow because of a notification
            _logger.exception('ARMC: SMS sending failed')
            return False

    @api.model
    def whatsapp_available(self):
        return 'whatsapp.template' in self.env and 'whatsapp.composer' in self.env

    @api.model
    def send_whatsapp(self, record, template_name):
        """Send an approved WhatsApp template (Odoo Enterprise WhatsApp app) on `record`.

        The template is looked up by its name and must be approved and linked to the record's model.
        Returns True when the message was queued, False otherwise (the caller decides the fallback).
        """
        if not template_name or not self.whatsapp_available():
            return False
        Template = self.env['whatsapp.template'].sudo()
        domain = [('name', '=', template_name), ('model', '=', record._name)]
        if 'status' in Template._fields:
            domain.append(('status', '=', 'approved'))
        template = Template.search(domain, limit=1)
        if not template:
            _logger.warning('ARMC: WhatsApp template %r not found or not approved for %s', template_name, record._name)
            return False
        try:
            Composer = self.env['whatsapp.composer'].sudo().with_context(
                active_model=record._name, active_id=record.id, active_ids=record.ids)
            vals = {'wa_template_id': template.id}
            if 'res_model' in Composer._fields:
                vals['res_model'] = record._name
            if 'res_ids' in Composer._fields:
                vals['res_ids'] = repr(record.ids)
            composer = Composer.create(vals)
            if hasattr(composer, 'action_send_whatsapp_template'):
                composer.action_send_whatsapp_template()
            else:
                composer._send_whatsapp_template()
            return True
        except Exception:  # noqa: BLE001
            _logger.exception('ARMC: WhatsApp sending failed for template %r', template_name)
            return False
