from odoo import api, fields, models


class ArmcMessage(models.Model):
    _name = 'armc.message'
    _description = 'رسائل تواصل معنا'
    _order = 'create_date desc'
    _inherit = ['mail.thread']
    _rec_name = 'full_name'

    first = fields.Char('الاسم الأول', required=True)
    last = fields.Char('الاسم الأخير', required=True)
    full_name = fields.Char('الاسم', compute='_compute_full_name', store=True)
    phone = fields.Char('الجوال', required=True)
    email = fields.Char('البريد الإلكتروني', required=True)
    msg_type = fields.Selection([('inquiry', 'استفسار'), ('complaint', 'شكوى'), ('other', 'أخرى')], 'النوع', required=True, default='inquiry')
    body = fields.Text('الرسالة', required=True)
    attachment = fields.Binary('مرفق', attachment=True)
    attachment_name = fields.Char('اسم المرفق')
    state = fields.Selection([('new', 'جديدة'), ('done', 'تم الرد')], 'الحالة', default='new', tracking=True)

    @api.depends('first', 'last')
    def _compute_full_name(self):
        for rec in self:
            rec.full_name = ' '.join(filter(None, [rec.first, rec.last]))

    def action_done(self):
        self.write({'state': 'done'})
