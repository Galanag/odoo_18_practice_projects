# bakery_management/models/order_line.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class BakeryOrderLine(models.Model):
    _name = 'bakery.order.line'
    _description = 'Bakery Order Line'

    order_id = fields.Many2one('bakery.order', string='Order', required=True, ondelete='cascade')
    product_id = fields.Many2one('bakery.product', string='Product', required=True)
    quantity = fields.Float(string='Quantity', default=1.0, required=True)
    unit_price = fields.Float(string='Unit Price', required=True)
    tax_id = fields.Many2one('bakery.product.tax', string='Tax', related='product_id.tax_id', readonly=True)
    subtotal = fields.Float(string='Subtotal (excl. tax)', compute='_compute_subtotal', store=True)
    tax_amount = fields.Float(string='Tax Amount', compute='_compute_tax_amount', store=True)
    total_with_tax = fields.Float(string='Total (incl. tax)', compute='_compute_total_with_tax', store=True)

    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price

    @api.depends('subtotal', 'tax_id', 'tax_id.rate')
    def _compute_tax_amount(self):
        for line in self:
            if line.tax_id and line.tax_id.rate:
                line.tax_amount = line.subtotal * (line.tax_id.rate / 100)
            else:
                line.tax_amount = 0.0

    @api.depends('subtotal', 'tax_amount')
    def _compute_total_with_tax(self):
        for line in self:
            line.total_with_tax = line.subtotal + line.tax_amount

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            self.unit_price = self.product_id.price
            if not self.quantity:
                self.quantity = 1.0
        else:
            self.unit_price = 0.0

    @api.constrains('quantity')
    def _check_quantity_positive(self):
        for line in self:
            if line.quantity <= 0:
                raise ValidationError(_("Quantity must be positive."))

    @api.model
    def create(self, vals):
        return super(BakeryOrderLine, self).create(vals)

    def unlink(self):
        return super(BakeryOrderLine, self).unlink()