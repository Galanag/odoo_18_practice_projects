# from odoo import models, fields, api, _
#
# class CronOverdueSubmission(models.Model):
#     _name = 'assignment.cron'
#     _description = 'Cron Jobs for Assignments'
#
#     def auto_mark_missing(self):
#         overdue_assignments = self.env['assignment.assignment'].search([
#             ('state', '=', 'published'),
#             ('due_date', '<', fields.Datetime.now())
#         ])
#         for assignment in overdue_assignments:
#             submitted_students = assignment.submission_ids.mapped('student_id')
#             all_students = assignment.class_id.student_ids
#             missing_students = all_students - submitted_students
#             for student in missing_students:
#                 self.env['assignment.submission'].create({
#                     'assignment_id': assignment.id,
#                     'student_id': student.id,
#                     'state': 'draft',
#                     'comment': _('Missing submission (auto‑marked)')
#                 })