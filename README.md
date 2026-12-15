# موقع أفكار الريادة للاستشارات (ARMC)

تصميم أولي للعرض فقط — جميع الحقوق محفوظة © 2026 للمهندس عدنان البنا. يُمنع نسخ هذا التصميم أو استخدامه أو تنفيذه لدى أي جهة أخرى أو في أي مشروع آخر دون إذن كتابي مسبق.

## الصفحات

| العربية | English | الصفحة |
|---|---|---|
| `index.html` | `Main-EN.html` | الرئيسية |
| `About.html` | `About-EN.html` | من نحن |
| `Services.html` | `Services-EN.html` | خدماتنا |
| `Service-Management.html` | `Service-Management-EN.html` | الاستشارات الإدارية |
| `Service-Legal.html` | `Service-Legal-EN.html` | الخدمات القانونية |
| `Service-Accounting.html` | `Service-Accounting-EN.html` | الخدمات المالية والضريبية |
| `Booking.html` | `Booking-EN.html` | طلب استشارة |
| `Track.html` | `Track-EN.html` | تابع طلبك |
| `Careers.html` | `Careers-EN.html` | انضم إلينا |
| `Contact.html` | `Contact-EN.html` | تواصل معنا |
| `Admin.html` | — | لوحة الإدارة (الدخول برقم الجوال ورمز التحقق، والرابط في أسفل الموقع) |

الصفحات لا تُفهرس في محركات البحث (`noindex`) حتى الإطلاق الرسمي على نظام أودو.

## المجلدات

- `odoo/armc_website/` — إضافة أودو 19 الجاهزة للرفع على Odoo.sh (الصفحات والربط مع CRM والدفع وواتساب ولوحة الإدارة). طريقة التثبيت والإعداد في `odoo/armc_website/SETUP_AR.md`.

- `design/` — ملفات التصميم المصدرية (`*.dc.html`)، ومنها صفحة سير العمل المرجعية للفريق.
- `source/` — كود توليد الصفحات: المحتوى، والقوالب، والقاموس الإنجليزي.

## إعادة البناء

```bash
python3 source/build_site.py
```

يولّد ملفات التصميم ثم الصفحات الثابتة في جذر المستودع. ولتحديث صفحات إضافة أودو: `python3 source/build_odoo.py`.
