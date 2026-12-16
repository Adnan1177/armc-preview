from urllib.parse import urlparse

from odoo import api, fields, models

PAGE_NAMES = {
    'home': 'الرئيسية', 'about': 'من نحن', 'services': 'خدماتنا', 'svc_m': 'الاستشارات الإدارية',
    'svc_l': 'الخدمات القانونية', 'svc_a': 'الخدمات المالية والضريبية', 'booking': 'اطلب استشارة',
    'track': 'تابع طلبك', 'careers': 'انضم إلينا', 'contact': 'تواصل معنا',
}

SOURCE_NAMES = {
    'google': 'بحث قوقل', 'direct': 'زيارة مباشرة', 'instagram': 'إنستقرام', 'linkedin': 'لينكدإن',
    'tiktok': 'تيك توك', 'x': 'إكس (تويتر)', 'snapchat': 'سناب شات', 'other': 'مواقع أخرى',
}


class ArmcVisit(models.Model):
    """Daily page-view counters, shown under ARMC website > Site visits (no personal data is stored)."""
    _name = 'armc.visit'
    _description = 'ARMC page views'
    _order = 'day desc'

    day = fields.Date('اليوم', required=True, index=True)
    page = fields.Char(required=True)
    source = fields.Char(required=True)
    count = fields.Integer('الزيارات', default=0)
    page_name = fields.Selection(list(PAGE_NAMES.items()), 'الصفحة', compute='_compute_names', store=True)
    source_name = fields.Selection(list(SOURCE_NAMES.items()), 'المصدر', compute='_compute_names', store=True)

    @api.depends('page', 'source')
    def _compute_names(self):
        for rec in self:
            rec.page_name = rec.page if rec.page in PAGE_NAMES else False
            rec.source_name = rec.source if rec.source in SOURCE_NAMES else 'other'

    _day_page_source_uniq = models.Constraint('UNIQUE(day, page, source)', 'One counter per day, page and source.')

    @api.model
    def source_of(self, referrer, own_host):
        host = (urlparse(referrer or '').hostname or '').lower()
        if not host or host == own_host:
            return 'direct'
        for key, needles in (('google', ('google.',)), ('instagram', ('instagram.',)), ('linkedin', ('linkedin.', 'lnkd.in')),
                             ('tiktok', ('tiktok.',)), ('x', ('twitter.', 't.co', 'x.com')), ('snapchat', ('snapchat.',))):
            if any(n in host for n in needles):
                return key
        return 'other'

    @api.model
    def hit(self, page, source):
        self.env.cr.execute("""
            INSERT INTO armc_visit (day, page, source, page_name, source_name, count, create_uid, write_uid, create_date, write_date)
            VALUES ((now() AT TIME ZONE 'UTC')::date, %s, %s, %s, %s, 1, %s, %s, now() AT TIME ZONE 'UTC', now() AT TIME ZONE 'UTC')
            ON CONFLICT (day, page, source) DO UPDATE SET count = armc_visit.count + 1
        """, (page, source, page if page in PAGE_NAMES else None, source if source in SOURCE_NAMES else 'other',
              self.env.uid, self.env.uid))
