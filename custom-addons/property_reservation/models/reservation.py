from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import date


class PropertyReservation(models.Model):
    _name = 'property.reservation'
    _description = 'Property Reservation'
    _order = "reservation_date desc"

    name = fields.Char(
        string="Reservation Reference",
        required=True,
        copy=False,
        default='New'
    )

    unit_id = fields.Many2one(
        'product.product',
        string="Property Unit",
        required=True
    )

    customer_id = fields.Many2one(
        'res.partner',
        string="Customer",
        required=True
    )

    reservation_date = fields.Date(
        string="Reservation Date",
        default=fields.Date.today
    )

    expiry_date = fields.Date(
        string="Expiry Date"
    )

    reservation_fee = fields.Float(
        string="Reservation Fee"
    )

    sales_contract_id = fields.Many2one(
        'sale.order',
        string="Sales Contract"
    )

    payment_id = fields.Many2one(
        'account.move',
        string="Reservation Invoice"
    )

    state = fields.Selection([
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('expired', 'Expired'),
        ('cancelled', 'Cancelled')
    ], default='pending', tracking=True)

    invoice_count = fields.Integer(
        string="Invoices",
        compute="_compute_invoice_count"
    )

    sale_count = fields.Integer(
        string="Sales Contracts",
        compute="_compute_sale_count"
    )

    unit_available = fields.Boolean(
        string="Unit Available",
        compute="_compute_unit_available"
    )

    # ---------------------------------------------------
    # CREATE
    # ---------------------------------------------------

    @api.model
    def create(self, vals):

        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code(
                'property.reservation'
            ) or 'New'

        record = super(PropertyReservation, self).create(vals)

        record._check_double_reservation()

        return record

    # ---------------------------------------------------
    # CONSTRAINTS
    # ---------------------------------------------------

    @api.constrains('unit_id', 'state')
    def _check_double_reservation(self):

        for rec in self:

            if rec.state in ['pending', 'confirmed']:

                existing = self.search([
                    ('unit_id', '=', rec.unit_id.id),
                    ('state', 'in', ['pending', 'confirmed']),
                    ('id', '!=', rec.id)
                ])

                if existing:
                    raise ValidationError(
                        _("This property unit is already reserved.")
                    )

    # ---------------------------------------------------
    # COMPUTE FIELDS
    # ---------------------------------------------------

    def _compute_invoice_count(self):

        for rec in self:

            rec.invoice_count = self.env['account.move'].search_count([
                ('id', '=', rec.payment_id.id)
            ])

    def _compute_sale_count(self):

        for rec in self:

            rec.sale_count = self.env['sale.order'].search_count([
                ('id', '=', rec.sales_contract_id.id)
            ])

    def _compute_unit_available(self):

        for rec in self:

            reserved = self.search([
                ('unit_id', '=', rec.unit_id.id),
                ('state', 'in', ['pending', 'confirmed'])
            ])

            rec.unit_available = not bool(reserved)

    # ---------------------------------------------------
    # ACTIONS
    # ---------------------------------------------------

    def action_confirm(self):

        for rec in self:

            rec.state = 'confirmed'

    def action_cancel(self):

        for rec in self:

            rec.state = 'cancelled'

    # ---------------------------------------------------
    # CONVERT TO SALES CONTRACT
    # ---------------------------------------------------

    def action_convert_to_sale(self):

        for rec in self:

            sale = self.env['sale.order'].create({

                'partner_id': rec.customer_id.id,

                'order_line': [(0, 0, {
                    'product_id': rec.unit_id.id,
                    'product_uom_qty': 1,
                    'price_unit': rec.unit_id.list_price
                })]

            })

            rec.sales_contract_id = sale.id
            rec.state = 'confirmed'

    # ---------------------------------------------------
    # CREATE RESERVATION FEE INVOICE
    # ---------------------------------------------------

    def action_create_invoice(self):

        for rec in self:

            if rec.reservation_fee <= 0:
                raise ValidationError(
                    _("Reservation fee must be greater than zero.")
                )

            invoice = self.env['account.move'].create({

                'move_type': 'out_invoice',

                'partner_id': rec.customer_id.id,

                'invoice_line_ids': [(0, 0, {

                    'name': 'Reservation Fee',

                    'quantity': 1,

                    'price_unit': rec.reservation_fee

                })]

            })

            rec.payment_id = invoice.id

    # ---------------------------------------------------
    # AUTO EXPIRE RESERVATIONS
    # ---------------------------------------------------

    def check_expired_reservations(self):

        today = date.today()

        reservations = self.search([
            ('state', '=', 'pending'),
            ('expiry_date', '<', today)
        ])

        for rec in reservations:
            rec.state = 'expired'

    # ---------------------------------------------------
    # SMART BUTTON ACTIONS
    # ---------------------------------------------------

    def action_view_sale(self):

        return {
            'type': 'ir.actions.act_window',
            'name': 'Sales Contract',
            'view_mode': 'form',
            'res_model': 'sale.order',
            'res_id': self.sales_contract_id.id,
        }

    def action_view_invoice(self):

        return {
            'type': 'ir.actions.act_window',
            'name': 'Reservation Invoice',
            'view_mode': 'form',
            'res_model': 'account.move',
            'res_id': self.payment_id.id,
        }