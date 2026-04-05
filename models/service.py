from odoo import models, fields

class Service(models.Model):
    _name = 'appointment.service'
    _description = 'Appointment Service'

    name = fields.Char(string='Service Name', required=True)
    duration = fields.Integer(string='Duration (minutes)', required=True)
    price = fields.Float(string='Price', required=True)
    description = fields.Text(string='Description')