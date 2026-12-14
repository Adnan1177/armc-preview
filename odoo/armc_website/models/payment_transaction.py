from odoo import api, models


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    @api.model_create_multi
    def create(self, vals_list):
        txs = super().create(vals_list)
        for tx in txs:
            lead = tx.invoice_ids.armc_lead_id[:1]
            if lead and lead.armc_ref:
                # After paying, bring the customer back to the booking confirmation step.
                tx.landing_route = f'/booking?done={lead.armc_ref}'
        return txs

    def _post_process(self):
        super()._post_process()
        for tx in self.filtered(lambda t: t.state == 'done'):
            tx.invoice_ids.armc_lead_id.armc_mark_paid()
