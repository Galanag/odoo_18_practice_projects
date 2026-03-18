# from odoo import models, fields
#
# class Student(models.Model):
#     _name = 'assignment.student'
#     _description = 'Student'
#     _inherit = ['mail.thread', 'mail.activity.mixin']
#     _inherits = {'res.partner': 'partner_id'}
#
#     partner_id = fields.Many2one('res.partner', required=True, ondelete='cascade', auto_join=True)
#     class_id = fields.Many2one('assignment.class', string='Class', required=True)
#     roll_number = fields.Char(string='Roll Number')
#     parent_id = fields.Many2one('res.partner', string='Parent/Guardian')