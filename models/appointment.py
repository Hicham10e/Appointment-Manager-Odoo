from odoo import models, fields

class Appointment(models.Model):
    _name = 'appointment.appointment'
    _description = 'Appointment'

    customer_name = fields.Char(string='Customer Name', required=True)
    appointment_date = fields.Datetime(string='Appointment Date', required=True)
    service_id = fields.Many2one('appointment.service', string='Service', required=True)
    notes = fields.Text(string='Notes')
    status = fields.Selection([
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('canceled', 'Canceled')
    ], string='Status', default='scheduled', required=True)
    phone_number = fields.Char(string='Phone Number')
    email = fields.Char(string='Email')

    def action_scheduled(self):
        self.status = 'scheduled'

    def action_completed(self):
        self.status = 'completed'
    
    def action_canceled(self):
        self.status = 'canceled'