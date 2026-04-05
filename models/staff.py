from odoo import models, fields

class Staff(models.Model):
    _name = 'appointment.staff'
    _description = 'Appointment Staff Member'

    name = fields.Char(string='Staff Name', required=True)
    role = fields.Char(string='Role')
    email = fields.Char(string='Email')
    phone_number = fields.Char(string='Phone Number')
    service= fields.Many2many('appointment.service', string='Services Offered')