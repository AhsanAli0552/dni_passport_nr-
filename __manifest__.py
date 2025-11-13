# -*- coding: utf-8 -*-
{
    'name': "CYB DNI NR",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """
Long description of module's purpose
    """,
    'author': "Cybat",
    'website': "https://www.yourcompany.com",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['contacts','account','sale'],
    'data': [
        # 'security/ir.model.access.csv',
        'views/dni_passport_nr.xml',
        'views/field_add_sale_order.xml',
        'views/field_add_invoice_report.xml',
    ],
}

