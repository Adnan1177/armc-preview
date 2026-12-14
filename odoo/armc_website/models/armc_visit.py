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
    """Daily page-view counters for the admin dashboard (no personal data is stored)."""
    _name = 'armc.visit'
    _description = 'ARMC page views'
    _order = 'day desc'

    day = fields.Date(required=True, index=True)
    page = fields.Char(required=True)
    source = fields.Char(required=True)
    count = fields.Integer(default=0)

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
            INSERT INTO armc_visit (day, page, source, count, create_uid, write_uid, create_date, write_date)
            VALUES ((now() AT TIME ZONE 'UTC')::date, %s, %s, 1, %s, %s, now() AT TIME ZONE 'UTC', now() AT TIME ZONE 'UTC')
            ON CONFLICT (day, page, source) DO UPDATE SET count = armc_visit.count + 1
        """, (page, source, self.env.uid, self.env.uid))
