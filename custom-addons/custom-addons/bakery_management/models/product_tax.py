# bakery_management/models/product_tax.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class BakeryProductTax(models.Model):
    _name = 'bakery.product.tax'
    _description = 'Product Tax / VAT'

    name = fields.Char(string='Tax Name', required=True)
    rate = fields.Float(string='Tax Rate (%)', required=True, default=0.0, help='Percentage, e.g., 20 for 20% VAT')
    active = fields.Boolean(string='Active', default=True)

    @api.constrains('rate')
    def _check_rate_positive(self):
        for tax in self:
            if tax.rate < 0:
                raise ValidationError(_("Tax rate cannot be negative."))