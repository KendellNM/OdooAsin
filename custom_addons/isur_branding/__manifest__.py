# -*- coding: utf-8 -*-
{
    'name': 'ISUR Branding & Roles',
    'version': '18.0.1.0.0',
    'category': 'Services/ISUR',
    'summary': 'Branding corporativo ISUR (Peru) + roles por departamento + dark mode',
    'description': """
ISUR Branding & Roles
=====================
- Tema visual amarillo + rojo (backend, frontend, login, reportes PDF)
- Empresa ISUR S.A.C. (Peru, PEN, RUC placeholder)
- 5 grupos de seguridad: finanzas, rrhh, direccion, ingenieros, trainees
- Dashboards y menus por departamento
- Toggle dark mode persistente por usuario
- Logo wordmark "ISUR" generado como SVG
""",
    'author': 'ISUR',
    'website': 'https://isur.example',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'web_editor',
        'portal',
        'hr',
        'hr_contract',
        'hr_attendance',
        'hr_holidays',
        'hr_expense',
        'hr_timesheet',
        'account',
        'sale',
        'sale_management',
        'crm',
        'project',
        'board',
        'l10n_pe',
    ],
    'data': [
        'security/isur_groups.xml',
        'security/isur_security.xml',
        'security/ir.model.access.csv',
        'data/isur_company_data.xml',
        'data/isur_users_data.xml',
        'data/isur_dark_mode_data.xml',
        'views/isur_company_views.xml',
        'views/isur_assets.xml',
        'views/isur_frontend_assets.xml',
        'views/isur_user_views.xml',
        'views/isur_menus.xml',
        'views/isur_dashboards.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'isur_branding/static/src/js/isur_dark_mode.js',
        ],
        'web._assets_primary_variables': [
            'isur_branding/static/src/scss/isur_primary.scss',
        ],
        'web.assets_backend_dark': [
            'isur_branding/static/src/scss/isur_dark.scss',
        ],
        'web.assets_frontend': [
            'isur_branding/static/src/scss/isur_frontend.scss',
        ],
        'web.assets_web': [
            'isur_branding/static/src/scss/isur_backend.scss',
        ],
    },
    'images': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'post_init_hook': 'post_init_hook',
}
