from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    armc_lead_id = fields.Many2one('crm.lead', 'طلب الموقع', copy=False, index='btree_not_null')
