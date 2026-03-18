# File: student_assignment/__manifest__.py
{
    'name': 'Student Assignment Management System',
    'version': '1.0',
    'summary': 'Manage student assignments, tracking, and grading',
    'description': """
        A system for teachers and administrators to create, track, and evaluate 
        student-submitted assignments.
    """,
    'category': 'Education',
    'author': 'Galana',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}