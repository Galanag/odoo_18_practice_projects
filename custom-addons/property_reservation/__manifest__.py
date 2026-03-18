{
    'name': 'Property Reservation',
    'version': '1.0',
    'summary': 'Property Reservation and Booking Management',
    'category': 'Real Estate',
    'author': 'Your Company',
    'depends': ['base', 'contacts', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/reservation_views.xml',
        'data/reservation_cron.xml'
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}