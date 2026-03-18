# File: student_assignment/models/models.py
from odoo import models, fields, api


class Student(models.Model):
    _name = 'student.student'
    _description = 'Student Profile'

    name = fields.Char(string='Name', required=True)
    grade = fields.Char(string='Grade/Class')
    section = fields.Char(string='Section')
    email = fields.Char(string='Email')

    submission_ids = fields.One2many('student.submission', 'student_id', string='Submissions')


class Assignment(models.Model):
    _name = 'student.assignment'
    _description = 'Student Assignment'

    name = fields.Char(string='Title', required=True)
    subject = fields.Char(string='Subject', required=True)
    description = fields.Html(string='Description')
    due_date = fields.Date(string='Due Date')
    total_marks = fields.Float(string='Total Marks')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('closed', 'Closed')
    ], string='Status', default='draft', tracking=True)

    submission_ids = fields.One2many('student.submission', 'assignment_id', string='Submissions')

    def action_publish(self):
        self.state = 'active'

    def action_close(self):
        self.state = 'closed'


class Submission(models.Model):
    _name = 'student.submission'
    _description = 'Assignment Submission'

    assignment_id = fields.Many2one('student.assignment', string='Assignment', required=True, ondelete='cascade')
    student_id = fields.Many2one('student.student', string='Student', required=True)
    submission_date = fields.Date(string='Submission Date', default=fields.Date.context_today)
    marks_obtained = fields.Float(string='Marks Obtained')
    feedback = fields.Text(string='Feedback')
    state = fields.Selection([
        ('pending', 'Pending'),
        ('submitted', 'Submitted'),
        ('reviewed', 'Reviewed'),
        ('graded', 'Graded'),
        ('missing', 'Missing')
    ], string='Status', default='pending')

    # Actions for state transitions
    def action_mark_submitted(self):
        for rec in self:
            rec.state = 'submitted'

    def action_mark_reviewed(self):
        for rec in self:
            rec.state = 'reviewed'

    def action_mark_graded(self):
        for rec in self:
            rec.state = 'graded'

    def action_mark_missing(self):
        for rec in self:
            rec.state = 'missing'