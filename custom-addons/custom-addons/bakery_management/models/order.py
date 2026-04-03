# bakery_management/models/order.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class BakeryOrder(models.Model):
    _name = 'bakery.order'
    _description = 'Bakery Order'
    _order = 'id desc'

    customer_name = fields.Char(string='Customer Name', required=True)
    customer_code = fields.Char(string='Customer Code', readonly=True)
    order_line_ids = fields.One2many('bakery.order.line', 'order_id', string='Order Lines')
    total_amount = fields.Float(string='Total Amount (excl. tax)', compute='_compute_total_amount', store=True)
    total_tax = fields.Float(string='Total Tax', compute='_compute_total_amount', store=True)
    total_with_tax = fields.Float(string='Grand Total (incl. tax)', compute='_compute_total_amount', store=True)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True)
    active = fields.Boolean(string='Active', default=True)

    @api.depends('order_line_ids.subtotal', 'order_line_ids.tax_amount', 'order_line_ids.total_with_tax')
    def _compute_total_amount(self):
        for order in self:
            order.total_amount = sum(order.order_line_ids.mapped('subtotal'))
            order.total_tax = sum(order.order_line_ids.mapped('tax_amount'))
            order.total_with_tax = sum(order.order_line_ids.mapped('total_with_tax'))

    @api.onchange('customer_name')
    def _onchange_customer_name(self):
        if self.customer_name:
            words = self.customer_name.split()
            code = ''.join(word[0].upper() for word in words if word)
            self.customer_code = code
            if len(self.customer_name) < 3:
                return {
                    'warning': {
                        'title': _('Short Name'),
                        'message': _('Customer name is very short. Please confirm it is correct.'),
                    }
                }
        else:
            self.customer_code = False

    @api.constrains('customer_name')
    def _check_customer_name(self):
        for order in self:
            if order.customer_name and len(order.customer_name.strip()) == 0:
                raise ValidationError(_("Customer name cannot be empty."))

    @api.model
    def create(self, vals):
        if 'status' not in vals:
            vals['status'] = 'draft'
        order = super(BakeryOrder, self).create(vals)
        return order

    def write(self, vals):
        if 'status' in vals and vals['status'] in ['confirmed', 'done']:
            for order in self:
                if order.total_amount == 0:
                    raise ValidationError(_("Cannot confirm order with zero total amount."))
        return super(BakeryOrder, self).write(vals)

    def unlink(self):
        for order in self:
            if order.status not in ['draft', 'cancelled']:
                raise ValidationError(_("Cannot delete order with status '%s'. Only draft or cancelled orders can be deleted.") % order.status)
        return super(BakeryOrder, self).unlink()

    def action_confirm(self):
        self.write({'status': 'confirmed'})

    def action_done(self):
        self.write({'status': 'done'})

    def action_cancel(self):
        self.write({'status': 'cancelled'})

    def action_set_draft(self):
        self.write({'status': 'draft'})

    def action_archive(self):
        self.write({'active': not self.active})

    def action_order_statistics(self):
        data = self.read_group(
            domain=[],
            fields=['total_with_tax'],
            groupby=['status'],
            lazy=False
        )
        if not data:
            message = _("No orders found.")
        else:
            lines = ["%s: total = %.2f" % (g['status'], g['total_with_tax']) for g in data]
            message = _("Order statistics (by status):\n- %s") % "\n- ".join(lines)
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Order Statistics'),
                'message': message,
                'type': 'info',
                'sticky': False,
            }
        }

    def create_sample_order(self, *args, **kwargs):
        """Fixed: accepts extra arguments from button call."""
        products = self.env['bakery.product'].search([])
        if not products:
            product = self.env['bakery.product'].create({
                'name': 'Demo Croissant',
                'price': 2.5,
                'stock': 100,
            })
            products = product
        order = self.create({
            'customer_name': 'Sample Customer',
            'status': 'draft',
        })
        self.env['bakery.order.line'].create({
            'order_id': order.id,
            'product_id': products[0].id,
            'quantity': 2,
            'unit_price': products[0].price,
        })
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Sample Order Created'),
                'message': _('Sample order #%s has been created.') % order.id,
                'type': 'success',
                'sticky': False,
            }
        }