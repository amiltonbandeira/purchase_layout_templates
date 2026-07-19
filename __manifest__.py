# -*- coding: utf-8 -*-
{
    'name': 'Purchase Layout Templates',
    'version': '18.0.1.0.0',
    'category': 'Inventory/Purchase',
    'summary': 'Purchase Layout Templates (ECF / RFQ) - AO & INT',
    'author': 'Amilton Bandeira',
    'depends': [
        'base',
        'purchase',
    ],
    'data': [
        'report/purchase_layout_actions.xml',
        'report/purchase_layout_ft_nc_ao2_templates.xml',
        'report/purchase_layout_ft_nc_int_templates.xml',
        'views/purchase_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
