from odoo import api, fields, models

from .armc_tools import SERVICES


class ArmcReview(models.Model):
    _name = 'armc.review'
    _description = 'تقييمات العملاء'
    _order = 'create_date desc'
    _inherit = ['mail.thread']

    name = fields.Char('اسم العميل كما يظهر', required=True, help='يظهر في الموقع، مثل: أ. م.')
    lead_id = fields.Many2one('crm.lead', 'الطلب', ondelete='set null')
    partner_id = fields.Many2one('res.partner', 'العميل', related='lead_id.partner_id', store=True)
    service = fields.Selection(list(SERVICES.items()), 'الخدمة', required=True, default='m')
    sub_service = fields.Char('الخدمة الفرعية')
    stars = fields.Integer('التقييم', default=5, required=True)
    text = fields.Text('نص التقييم', required=True)
    state = fields.Selection([('pending', 'بانتظار المراجعة'), ('shown', 'معروض'), ('hidden', 'مخفي')],
                             'الحالة', default='pending', required=True, tracking=True)
    on_home = fields.Boolean('إبراز في الرئيسية', tracking=True)

    _stars_range = models.Constraint('CHECK(stars BETWEEN 1 AND 5)', 'التقييم من 1 إلى 5.')

    def action_show(self):
        self.write({'state': 'shown'})

    def action_hide(self):
        self.write({'state': 'hidden', 'on_home': False})

    @api.model
    def public_list(self, scope):
        """Approved reviews for a page: scope is 'home' or a service key (m/l/a)."""
        domain = [('state', '=', 'shown')]
        domain += [('on_home', '=', True)] if scope == 'home' else [('service', '=', scope)]
        return self.sudo().search(domain, limit=6)
