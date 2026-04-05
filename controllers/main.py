from odoo import http
from odoo.http import request
import logging
from datetime import datetime
_logger = logging.getLogger(__name__)

class AppointmentWebsite(http.Controller):
    @http.route('/appointments', auth='public', type='http', website=True)
    def get_appointments(self, **kwargs):
        _logger.info("Accessing the appointment form page.")
        return request.render('appointment_manager.appointment_form_template', {})
    
    @http.route('/create_appointment', type='http', auth='public', methods=['POST'], website=True)
    def create_appointment(self, **post):
        name = post.get('name')
        email = post.get('email')
        service = post.get('service')
        date = post.get('date')

        # Resolve service: accept an ID or a name (create if missing)
        service_rec = None
        if service:
            try:
                service_id = int(service)
                service_rec = request.env['appointment.service'].sudo().browse(service_id)
                if not service_rec.exists():
                    service_rec = None
            except (ValueError, TypeError):
                service_rec = request.env['appointment.service'].sudo().search([('name', '=', service)], limit=1)
                if not service_rec:
                    # Create service with sensible defaults for required fields
                    try:
                        service_rec = request.env['appointment.service'].sudo().create({
                            'name': service,
                            'duration': 60,
                            'price': 0.0,
                        })
                    except Exception as e:
                        _logger.exception('Failed to create service %s: %s', service, e)
                        service_rec = None

        # Normalize date to a datetime string if only a date provided
        appointment_dt = None
        if date:
            try:
                if len(date) == 10:
                    appointment_dt = date + ' 00:00:00'
                else:
                    # Try to parse and reformat
                    dt = datetime.fromisoformat(date)
                    appointment_dt = dt.strftime('%Y-%m-%d %H:%M:%S')
            except Exception:
                appointment_dt = date

        # Create record using correct field names
        appointment = request.env['appointment.appointment'].sudo().create({
            'customer_name': name,
            'email': email,
            'service_id': service_rec.id if service_rec else False,
            'appointment_date': appointment_dt,
            'notes': post.get('notes') or False,
            'phone_number': post.get('phone') or False,
        })

        # Send confirmation email if template exists
        try:
            template = request.env.ref('appointment_manager.appointment_confirmation_email')
            if template:
                template.send_mail(appointment.id, force_send=True)
        except Exception as e:
            _logger.warning('Failed to send confirmation email: %s', e)

        return request.render('appointment_manager.appointment_success_template', {})