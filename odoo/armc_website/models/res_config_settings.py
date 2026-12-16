from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    armc_fee_product_id = fields.Many2one(
        'product.product', 'منتج رسوم الجلسة الأولى', config_parameter='armc_website.fee_product_id',
        help='سعر هذا المنتج وضريبته هما ما يدفعه العميل عند طلب الاستشارة.')
    armc_otp_channel = fields.Selection(
        [('whatsapp', 'واتساب (والرسالة النصية احتياطًا)'), ('sms', 'رسالة نصية فقط')],
        'إرسال رمز التحقق عبر', config_parameter='armc_website.otp_channel', default='whatsapp')
    armc_wa_otp_template = fields.Char('قالب واتساب لرمز التحقق', config_parameter='armc_website.wa_otp_template', default='armc_otp')
    armc_wa_invoice_template = fields.Char('قالب واتساب للفاتورة', config_parameter='armc_website.wa_invoice_template', default='armc_invoice')
    armc_wa_tpl_exc_info = fields.Char('قالب: بحاجة إلى معلومات', config_parameter='armc_website.wa_tpl_exc_info', default='armc_exc_info')
    armc_wa_tpl_exc_resched = fields.Char('قالب: تأجيل الموعد', config_parameter='armc_website.wa_tpl_exc_resched', default='armc_exc_resched')
    armc_wa_tpl_exc_cancel = fields.Char('قالب: إلغاء الطلب', config_parameter='armc_website.wa_tpl_exc_cancel', default='armc_exc_cancel')
    armc_lead_user_id = fields.Many2one(
        'res.users', 'مسؤول طلبات الموقع', config_parameter='armc_website.lead_user_id',
        help='كل طلب استشارة جديد من الموقع يُسند لهذا المستخدم ويظهر في «My Pipeline» عنده. اتركه فارغًا ليبقى الطلب بلا مسؤول.')
    armc_lead_team_id = fields.Many2one(
        'crm.team', 'فريق المبيعات لطلبات الموقع', config_parameter='armc_website.lead_team_id')
    armc_whatsapp_number = fields.Char(
        'رقم واتساب «راسلنا»', config_parameter='armc_website.whatsapp_number',
        help='بالصيغة الدولية بدون + أو أصفار، مثل 9665XXXXXXXX')
    armc_otp_debug = fields.Boolean(
        'وضع التجربة لرمز التحقق', config_parameter='armc_website.otp_debug',
        help='للنسخة التجريبية فقط: يُكتب الرمز في سجل الخادم بدل إرساله. لا تفعّله في الإنتاج.')

    # Home page sections (switch a section off to hide it from the home page)
    armc_home_hide_services = fields.Boolean('إخفاء قسم «خدماتنا»', config_parameter='armc_website.home_hide_services')
    armc_home_hide_why = fields.Boolean('إخفاء قسم «لماذا تختار ARMC»', config_parameter='armc_website.home_hide_why')
    armc_home_hide_journey = fields.Boolean('إخفاء قسم «رحلتك معنا»', config_parameter='armc_website.home_hide_journey')
    armc_home_hide_reviews = fields.Boolean('إخفاء قسم «آراء العملاء»', config_parameter='armc_website.home_hide_reviews')
    armc_home_hide_cta = fields.Boolean('إخفاء قسم الدعوة لطلب الاستشارة', config_parameter='armc_website.home_hide_cta')
