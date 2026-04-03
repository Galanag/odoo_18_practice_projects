{
    'name': 'Bakery Management',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Manage bakery products and customer orders',
    'description': """
        Odoo module to manage bakery products and customer orders.
        Demonstrates ORM methods and API decorators.
    """,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'views/order_views.xml',
        'views/tax_views.xml',
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': True,
}