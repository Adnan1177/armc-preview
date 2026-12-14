from odoo import api, fields, models


class ArmcApplication(models.Model):
    _name = 'armc.application'
    _description = 'طلبات انضم إلينا'
    _order = 'create_date desc'
    _inherit = ['mail.thread']
    _rec_name = 'full_name'

    kind = fields.Selection([('job', 'توظيف'), ('train', 'تدريب')], 'النوع', required=True, default='job')
    first = fields.Char('الاسم الأول', required=True)
    last = fields.Char('الاسم الأخير', required=True)
    full_name = fields.Char('الاسم', compute='_compute_full_name', store=True)
    phone = fields.Char('الجوال', required=True)
    email = fields.Char('البريد الإلكتروني', required=True)
    city = fields.Char('المدينة')
    qual = fields.Char('المؤهل')
    major = fields.Char('التخصص')
    experience = fields.Char('سنوات الخبرة')
    start = fields.Char('متى يمكنه البدء')
    university = fields.Char('الجامعة أو الجهة التعليمية')
    period = fields.Char('فترة التدريب')
    training_type = fields.Char('نوع التدريب')
    linkedin = fields.Char('LinkedIn')
    bio = fields.Text('نبذة')
    birkman = fields.Char('مقياس بيركمان')
    cv = fields.Binary('السيرة الذاتية', attachment=True)
    cv_name = fields.Char('اسم الملف')
    state = fields.Selection([('new', 'جديد'), ('review', 'قيد المراجعة'), ('interview', 'مقابلة'),
                              ('accepted', 'مقبول'), ('rejected', 'مرفوض')], 'الحالة', default='new', tracking=True)

    @api.depends('first', 'last')
    def _compute_full_name(self):
        for rec in self:
            rec.full_name = ' '.join(filter(None, [rec.first, rec.last]))
