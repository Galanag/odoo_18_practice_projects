# todo_app/__manifest__.py
{
    'name': 'To-Do App',
    'version': '1.0',
    'summary': 'Simple To-Do task manager',
    'category': 'Productivity',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/todo_task_views.xml',
    ],
    'installable': True,
    'application': True,
}