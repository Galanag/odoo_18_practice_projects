# from odoo import models, fields, api, _
# from odoo.exceptions import ValidationError
#
# class Assignment(models.Model):
#     _name = 'assignment.assignment'
#     _description = 'Assignment'
#     _inherit = ['mail.thread', 'mail.activity.mixin']
#     _order = 'due_date asc'
#
#     name = fields.Char(string='Title', required=True, tracking=True)
#     subject_id = fields.Many2one('assignment.subject', string='Subject', required=True, tracking=True)
#     description = fields.Html(string='Description', sanitize=True, strip_style=False)
#     due_date = fields.Datetime(string='Due Date', required=True, tracking=True)
#     total_marks = fields.Float(string='Total Marks', digits=(16, 2), tracking=True)
#     class_id = fields.Many2one('assignment.class', string='Class', required=True, tracking=True)
#     teacher_id = fields.Many2one('res.users', string='Teacher', default=lambda self: self.env.user, tracking=True)
#     state = fields.Selection([
#         ('draft', 'Draft'),
#         ('published', 'Published'),
#         ('closed', 'Closed')
#     ], default='draft', string='Status', tracking=True, group_expand='_expand_states')
#
#     submission_count = fields.Integer(string='Total Submissions', compute='_compute_submission_stats')
#     graded_count = fields.Integer(string='Graded', compute='_compute_submission_stats')
#     pending_count = fields.Integer(string='Pending', compute='_compute_submission_stats')
#     overdue_count = fields.Integer(string='Overdue', compute='_compute_submission_stats')
#     average_grade = fields.Float(string='Average Grade', compute='_compute_submission_stats', digits=(16,2))
#
#     submission_ids = fields.One2many('assignment.submission', 'assignment_id', string='Submissions')
#
#     @api.depends('submission_ids.state', 'submission_ids.grade')
#     def _compute_submission_stats(self):
#         for record in self:
#             subs = record.submission_ids
#             record.submission_count = len(subs)
#             record.graded_count = len(subs.filtered(lambda s: s.grade is not False))
#             record.pending_count = len(subs.filtered(lambda s: s.state == 'draft'))
#             record.overdue_count = len(subs.filtered(lambda s: s.is_late))
#             grades = subs.filtered(lambda s: s.grade).mapped('grade')
#             record.average_grade = sum(grades)/len(grades) if grades else 0.0
#
#     def _expand_states(self, states, domain, order):
#         return [key for key, val in type(self).state.selection]
#
#     def action_publish(self):
#         self.state = 'published'
#         self._notify_students()
#
#     def action_close(self):
#         self.state = 'closed'
#
#     def _notify_students(self):
#         students = self.class_id.student_ids
#         for student in students:
#             self.message_post(
#                 body=_("New assignment published: %s") % self.name,
#                 partner_ids=[student.partner_id.id],
#                 subtype_xmlid='mail.mt_comment'
#             )