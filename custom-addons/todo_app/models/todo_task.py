# todo_app/models/todo_task.py
from odoo import models, fields

class TodoTask(models.Model):
    _name = 'todo.task'
    _description = 'To-Do Task'

    description = fields.Char(string='Description', required=True)
    is_done = fields.Boolean(string='Is Done?', default=False)