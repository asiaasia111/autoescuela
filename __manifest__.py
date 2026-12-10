# -*- coding: utf-8 -*-
{
    'name': "Gestión de autoescuela",

    'summary': "Gestión de autoescuela ",

    'description': """
    Esto es un módulo de pruebas para una gestión de autoescuela.
    """,

    'author': "Asia",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '1.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'data/autoescuela_sequence.xml', # Para la secuencia.
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
   
    # Indicamos que trata de una aplicación:
    'application': True,
    
}

