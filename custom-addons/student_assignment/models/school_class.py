# from odoo import models, fields
#
# class Class(models.Model):
#     _name = 'assignment.class'
#     _description = 'Class/Grade'
#
#     name = fields.Char(string='Class Name', required=True)
#     section = fields.Char(string='Section')
#     student_ids = fields.One2many('assignment.student', 'class_id', string='Students')
#     teacher_ids = fields.Many2many('res.users', string='Class Teachers')