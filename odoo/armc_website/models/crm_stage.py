from odoo import fields, models


class CrmStage(models.Model):
    _inherit = 'crm.stage'

    armc_index = fields.Integer(
        'رقم المرحلة في «تابع طلبك»', default=-1,
        help='0–4 للجزء الأول (الاستشارة الأولى)، 5–9 للجزء الثاني (تنفيذ الخدمة)، و -1 لمرحلة لا تظهر للعميل.')
    armc_message = fields.Text('رسالة العميل', help='النص المعتمد للرسالة التي تصل العميل عند الانتقال لهذه المرحلة.')
    armc_wa_template = fields.Char(
        'قالب واتساب', help='اسم قالب واتساب المعتمد في أودو (على نموذج الفرص) الذي يُرسل عند الانتقال لهذه المرحلة.')
