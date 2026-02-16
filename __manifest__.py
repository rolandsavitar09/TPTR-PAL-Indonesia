{
    'name': 'TPTR PAL Indonesia',
    'version': '1.0',
    'summary': 'Test Procedure and Test Record Management System for PT PAL Indonesia',
    'description': 'Module for managing TPTR documents in Odoo 18',

    'author': 'PT PAL Indonesia',
    'website': 'https://www.pal.co.id',

    'category': 'Engineering',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'web',
        'mail'
    ],

    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        
        'views/tptr_document_views.xml',
        'views/tptr_document_menu.xml',

        'report/tptr_document_report.xml',
        'report/tptr_document_template.xml',
    ],

    'installable': True,
    'application': True,
}