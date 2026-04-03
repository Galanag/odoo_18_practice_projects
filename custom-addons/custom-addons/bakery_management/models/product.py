# bakery_management/models/product.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class BakeryProduct(models.Model):
    _name = 'bakery.product'
    _description = 'Bakery Product'
    _order = 'name'

    name = fields.Char(string='Product Name', required=True)
    price = fields.Float(string='Price', required=True, default=0.0)
    stock = fields.Float(string='Stock Quantity', default=0.0)
    availability = fields.Boolean(string='Available', compute='_compute_availability', store=True)
    double_price = fields.Float(string='Double Price', compute='_compute_double_price', store=True)
    tax_id = fields.Many2one('bakery.product.tax', string='Tax', help='Tax applied to this product')

    @api.depends('stock')
    def _compute_availability(self):
        for record in self:
            record.availability = record.stock > 0

    @api.depends('price')
    def _compute_double_price(self):
        for record in self:
            record.double_price = record.price * 2

    @api.constrains('price')
    def _check_price_positive(self):
        for record in self:
            if record.price < 0:
                raise ValidationError(_("Product price cannot be negative."))

    @api.constrains('stock')
    def _check_stock_non_negative(self):
        for record in self:
            if record.stock < 0:
                raise ValidationError(_("Stock cannot be negative."))

    @api.model
    def create(self, vals):
        product = super(BakeryProduct, self).create(vals)
        return product

    def write(self, vals):
        if 'price' in vals and vals['price'] < 0:
            raise ValidationError(_("Cannot set negative price via write."))
        return super(BakeryProduct, self).write(vals)

    def unlink(self):
        for product in self:
            if product.order_line_ids:
                raise ValidationError(_("Cannot delete product '%s' because it is used in one or more orders.") % product.name)
        return super(BakeryProduct, self).unlink()

    def action_show_expensive_products(self):
        all_products = self.search([])
        expensive_products = all_products.filtered(lambda p: p.price > 10)
        product_names = expensive_products.mapped('name')
        if product_names:
            message = _("Expensive products (price > 10):\n- %s") % "\n- ".join(product_names)
        else:
            message = _("No products with price greater than 10.")
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Product Info'),
                'message': message,
                'type': 'success',
                'sticky': False,
            }
        }

    def action_add_stock(self):
        for product in self:
            product.write({'stock': product.stock + 10})
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Stock Updated'),
                'message': _('Added 10 units to stock.'),
                'type': 'success',
                'sticky': False,
            }
        }