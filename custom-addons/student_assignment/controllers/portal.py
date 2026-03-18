# from odoo import http
# from odoo.http import request
# from odoo.addons.portal.controllers.portal import CustomerPortal
#
# class AssignmentPortal(CustomerPortal):
#
#     def _prepare_home_portal_values(self, counters):
#         values = super()._prepare_home_portal_values(counters)
#         student = request.env.user.partner_id.student_id
#         if student:
#             assignments_count = request.env['assignment.assignment'].search_count([
#                 ('class_id', '=', student.class_id.id),
#                 ('state', '=', 'published')
#             ])
#             values['assignments_count'] = assignments_count
#         return values
#
#     @http.route('/my/assignments', type='http', auth='user', website=True)
#     def portal_my_assignments(self, **kwargs):
#         student = request.env.user.partner_id.student_id
#         if not student:
#             return request.render('advanced_assignment_management.portal_no_student')
#         assignments = request.env['assignment.assignment'].search([
#             ('class_id', '=', student.class_id.id),
#             ('state', '=', 'published')
#         ])
#         submissions = request.env['assignment.submission'].search([
#             ('student_id', '=', student.id)
#         ])
#         values = {
#             'assignments': assignments,
#             'submissions': submissions,
#             'student': student,
#             'page_name': 'assignments'
#         }
#         return request.render('advanced_assignment_management.portal_assignments', values)