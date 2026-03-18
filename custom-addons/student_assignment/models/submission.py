# from odoo import models, fields, api, _
# from odoo.exceptions import ValidationError
#
# class Submission(models.Model):
#     _name = 'assignment.submission'
#     _description = 'Assignment Submission'
#     _inherit = ['mail.thread', 'mail.activity.mixin']
#     _order = 'submission_date desc'
#
#     assignment_id = fields.Many2one('assignment.assignment', string='Assignment', required=True, ondelete='cascade')
#     student_id = fields.Many2one('assignment.student', string='Student', required=True)
#     submission_date = fields.Datetime(string='Submission Date', default=fields.Datetime.now)
#     file = fields.Binary(string='Upload File', attachment=True)
#     file_name = fields.Char(string='File Name')
#     comment = fields.Text(string='Student Comment')
#     grade = fields.Float(string='Grade', digits=(16, 2), tracking=True)
#     feedback = fields.Text(string='Teacher Feedback', tracking=True)
#     state = fields.Selection([
#         ('draft', 'Not Submitted'),
#         ('submitted', 'Submitted'),
#         ('graded', 'Graded'),
#         ('reviewed', 'Reviewed')
#     ], default='draft', string='Status', tracking=True, required=True)
#
#     is_late = fields.Boolean(string='Late Submission', compute='_compute_late', store=True)
#     submission_duration = fields.Float(string='Duration (hours)', compute='_compute_duration')
#
#     @api.depends('assignment_id.due_date', 'submission_date')
#     def _compute_late(self):
#         for record in self:
#             record.is_late = record.submission_date and record.assignment_id.due_date and \
#                              record.submission_date > record.assignment_id.due_date
#
#     def _compute_duration(self):
#         for record in self:
#             if record.submission_date and record.assignment_id.due_date:
#                 delta = record.submission_date - record.assignment_id.due_date
#                 record.submission_duration = delta.total_seconds() / 3600.0
#
#     @api.constrains('grade')
#     def _check_grade(self):
#         for record in self:
#             if record.grade and record.grade > record.assignment_id.total_marks:
#                 raise ValidationError(_("Grade cannot exceed total marks."))
#
#     def action_mark_graded(self):
#         self.write({'state': 'graded'})
#         self.message_post_with_template('advanced_assignment_management.email_template_submission_graded')
#
#     def action_mark_reviewed(self):
#         self.write({'state': 'reviewed'})