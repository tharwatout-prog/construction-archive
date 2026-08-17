# -*- coding: utf-8 -*-
{
    'name': 'Construction Windows-Style Archive (v11)',
    'version': '19.0.1.1',
    'category': 'Operations/Construction',
    'summary': 'Electronic Archive for Construction companies with Windows Explorer Style (Clean List)',
    'description': """
        الأرشيف الإلكتروني لشركات المقاولات - الإصدار 11 النظيف:
        - واجهة عرض بأسلوب Windows Explorer.
        - إنشاء تلقائي لمجلدي (المكتب الفني، إدارة التنفيذ).
        - شاشة إدخال يدوية بالكامل لأنواع المستندات والأكواد.
        - سجل حركة المستندات (Log) مدعومة بالفلاتر الجانبية.
    """,
    'author': 'AI Professional Architect',
    'depends': ['base', 'mail'],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'views/archive_explorer_views.xml',
        'views/archive_log_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
