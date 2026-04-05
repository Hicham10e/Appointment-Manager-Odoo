# Appointment Manager Module

## Overview

**Appointment Manager** is a comprehensive Odoo module designed to manage and streamline appointment booking and scheduling operations. This module allows businesses to manage client appointments, services, and staff members efficiently. It provides a complete appointment management system with customer-facing booking interfaces, email confirmations, and administrative controls.

**Version:** 1.0  
**Author:** Mohamed Hicham  
**Category:** Service Management  
**Website Integration:** Yes  

---

## Features

### Core Functionality
- **Appointment Booking:** Create and manage customer appointments with detailed information
- **Service Management:** Define and manage available services with pricing and duration
- **Staff Management:** Manage staff members and their assigned services
- **Status Tracking:** Track appointment status (Scheduled, Completed, Canceled)
- **Customer Communication:** Automated email confirmation for booked appointments
- **Customer Portal:** Website-based appointment booking form for public customers
- **Contact Information:** Capture and store customer phone, email, and notes

### Administrative Features
- **Permission Management:** Role-based access control via security groups
- **Appointment Dashboard:** View all appointments in a user-friendly interface
- **Service Catalog:** Manage service offerings with pricing and duration
- **Staff Directory:** Maintain staff information and service assignments
- **Email Templates:** Customizable appointment confirmation emails
- **Reports:** Generate appointment tickets and reports

---

## Installation

### Prerequisites
- Odoo 14.0+ (or compatible version)
- Base module
- Website module

### Installation Steps

1. **Download the Module**
   ```
   Place the 'appointment_manager' folder in your Odoo custom_addons directory:
   /custom_addons/appointment_manager/
   ```

2. **Activate Developer Mode**
   - Log in to Odoo as an administrator
   - Go to Settings → Activate Developer Mode

3. **Install the Module**
   - Navigate to Apps menu
   - Search for "Appointment Manager"
   - Click Install button

4. **Verify Installation**
   - Check for the "Appointment Manager" menu in the left sidebar
   - Verify that models are created in the database

---

## Configuration

### Initial Setup

#### 1. Create Services
- Navigate to **Appointment Manager → Services**
- Click **Create** to add a new service
- Fill in required details:
  - **Service Name:** Name of the service offered
  - **Duration (minutes):** How long the service takes
  - **Price:** Cost of the service
  - **Description:** Optional details about the service

#### 2. Add Staff Members
- Go to **Appointment Manager → Staff**
- Click **Create** to add a new staff member
- Enter details:
  - **Staff Name:** Member's full name
  - **Role:** Position/title (optional)
  - **Email:** Contact email
  - **Phone Number:** Contact phone
  - **Services Offered:** Select multiple services this staff member can provide

#### 3. Configure Email Templates
- Navigate to Settings → Technical → Email Templates
- Locate "Appointment Confirmation Email" template
- Customize the email subject, body, and sender as needed
- Ensure the template is properly configured to use your email domain

#### 4. Set Security Permissions
- Go to Settings → Users & Companies → Users
- Assign users to appropriate groups:
  - **Appointment Manager User:** View and manage appointments
  - **Appointment Manager Admin:** Full control including service and staff management

---

## Data Models

### 1. Appointment Model (`appointment.appointment`)
Represents a customer appointment booking.

**Fields:**
| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `customer_name` | Char | Full name of the customer | Yes |
| `appointment_date` | Datetime | Date and time of appointment | Yes |
| `service_id` | Many2one | Associated service | Yes |
| `phone_number` | Char | Customer phone number | No |
| `email` | Char | Customer email address | No |
| `status` | Selection | Current appointment state | Yes |
| `notes` | Text | Additional notes/comments | No |

**Status Options:**
- `scheduled` - Appointment is booked and confirmed
- `completed` - Appointment has been completed
- `canceled` - Appointment was canceled

**Methods:**
```python
action_scheduled()    # Change status to scheduled
action_completed()    # Mark appointment as completed
action_canceled()     # Cancel the appointment
```

### 2. Service Model (`appointment.service`)
Defines available services offered by the business.

**Fields:**
| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `name` | Char | Service name | Yes |
| `duration` | Integer | Duration in minutes | Yes |
| `price` | Float | Service price | Yes |
| `description` | Text | Service description | No |

### 3. Staff Model (`appointment.staff`)
Manages staff members and their qualifications.

**Fields:**
| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `name` | Char | Staff member name | Yes |
| `role` | Char | Job title/role | No |
| `email` | Char | Email address | No |
| `phone_number` | Char | Contact number | No |
| `service` | Many2many | Services this staff can provide | No |

---

## Views and User Interface

### Menu Structure
```
Appointment Manager
├── Dashboard
├── Appointments
│   ├── All Appointments
│   ├── Scheduled
│   ├── Completed
│   └── Canceled
├── Services
│   └── Services List
├── Staff Members
│   └── Staff Directory
└── Configuration
    ├── Email Templates
    └── Permissions
```

### Available Views

#### **Appointment Management View**
- List view of all appointments
- Search and filter capabilities
- Status badges for quick identification
- Bulk actions for status updates
- Calendar view support

#### **Service Management View**
- Tree/List view of available services
- Edit service details
- View associated staff members
- Pricing overview

#### **Staff Directory View**
- Staff member listings
- Contact information display
- Service specializations
- Staff availability

---

## Website Forms and Templates

### Customer-Facing Appointment Form

**URL:** `/appointments`
- Public-facing appointment booking form
- No login required
- Form fields:
  - Customer Name (required)
  - Email Address (required)
  - Phone Number (optional)
  - Service Selection (required)
  
  - Appointment Date (required)
  - Notes/Comments (optional)

**Templates:**
- `appointment_form_template` - Main booking form
- `appointment_success_template` - Confirmation page after booking

---

## Email Templates

### Appointment Confirmation Email
**Template ID:** `appointment_confirmation_email`

**Variables:**
- `${object.name}` - Customer name
- `${object.service_id.name}` - Service name
- `${object.date_appointment}` - Appointment date
- `${user.email}` - Sender email (defaults to 'info@example.com')

**Features:**
- Automatically sent upon appointment creation
- HTML formatted email
- Personalized with customer and appointment details
- Includes service and date information

---

## REST API / Controllers

### Web Routes

#### 1. Get Appointment Form
**Route:** `/appointments`  
**Method:** GET  
**Auth:** Public  
**Response:** HTML form for appointment booking

**Example:**
```
GET /appointments HTTP/1.1
```

#### 2. Create New Appointment
**Route:** `/create_appointment`  
**Method:** POST  
**Auth:** Public  

**Parameters:**
```json
{
  "name": "Customer Name",
  "email": "customer@example.com",
  "phone": "+1234567890",
  "service": "Service Name or ID",
  "date": "2026-03-20 14:30:00",
  "notes": "Optional notes"
}
```

**Response:** Success page with confirmation details

**Behavior:**
- Accepts service by name or ID
- Auto-creates service if doesn't exist (with defaults)
- Sends confirmation email automatically
- Validates date format
- Returns formatted datetime

---

## Security and Access Control

### Permission Groups

**Appointment Manager User**
- View appointments
- Create new appointments
- Update appointment details
- View services
- View staff information

**Appointment Manager Admin**
- All User permissions plus:
- Delete appointments
- Manage services (create/edit/delete)
- Manage staff members (create/edit/delete)
- Configure email templates
- Access security settings

### Access Rules (`ir.model.access.csv`)
- Row-level security rules defined
- Model access controlled by group membership
- API access restricted to authenticated users (except specific public routes)

### Security XML (`appointment_security.xml`)
- Defines user groups
- Sets default access levels
- Manages inter-model permissions

---

## File Structure

```
appointment_manager/
├── __init__.py                          # Package initialization
├── __manifest__.py                      # Module manifest & metadata
├── models/
│   ├── __init__.py                      # Models package init
│   ├── appointment.py                   # Appointment model
│   ├── service.py                       # Service model
│   └── staff.py                         # Staff model
├── controllers/
│   ├── __init__.py                      # Controllers package init
│   └── main.py                          # Web routes & API handlers
├── views/
│   ├── base_menu.xml                    # Menu structure
│   ├── appointment_view.xml             # Appointment form/list views
│   ├── service_view.xml                 # Service management views
│   ├── staff_view.xml                   # Staff management views
│   ├── appointment_mail_templates.xml   # Email templates
│   ├── appointments_template.xml        # Website templates
│   └── appointment_success_template.xml # Success page template
├── reports/
│   └── appointment_ticket_template.xml  # Appointment ticket report
├── security/
│   ├── ir.model.access.csv              # Model access control
│   └── appointment_security.xml         # Security groups definition
├── static/
│   ├── description/
│   │   └── icon.png                     # Module icon
│   └── src/
│       └── css/                         # Custom stylesheets (if any)
└── README.md                            # This file
```

---

## Usage Examples

### Creating an Appointment via Backend

1. Go to **Appointment Manager → Appointments**
2. Click **Create**
3. Fill in appointment details:
   - Customer Name: "John Doe"
   - Service: Select from dropdown
   - Appointment Date: "2026-03-25 10:00:00"
   - Email: "john@example.com"
   - Phone: "+1234567890"
4. Click **Save**
5. System automatically sends confirmation email

### Creating an Appointment via Website

1. Customer visits `/appointments` URL
2. Fills out the booking form:
   - Name
   - Email
   - Phone (optional)
   - Select Service
   - Choose Date/Time
   - Add Notes (optional)
3. Click **Submit**
4. Receives confirmation page
5. Confirmation email sent automatically

### Managing Services

1. Go to **Appointment Manager → Services**
2. **Create** new service or **Edit** existing
3. Set pricing and duration
4. Save changes
5. Services immediately available in appointment booking

### Updating Appointment Status

1. Open appointment record
2. Click appropriate button:
   - **Mark as Scheduled** - Confirm pending appointment
   - **Mark as Completed** - Close completed appointment
   - **Cancel** - Cancel the appointment
3. Changes tracked in audit trail

---

## Troubleshooting

### Email Not Sending
**Problem:** Appointment confirmation emails not being sent

**Solutions:**
1. Verify SMTP settings in **Settings → Technical → Outgoing Mail Servers**
2. Check email template exists: `appointment_manager.appointment_confirmation_email`
3. Verify customer email field is populated
4. Check server logs for email errors

### Service Not Appearing in Booking Form
**Problem:** Created service not showing in dropdown

**Solutions:**
1. Ensure service has all required fields filled (name, duration, price)
2. Refresh the page (clear browser cache)
3. Check permissions - user may need "Appointment Manager User" group
4. Verify service is marked as active in service record

### Appointment Not Creating
**Problem:** Error when submitting appointment form

**Solutions:**
1. Check all required fields are filled
2. Verify date format is correct (YYYY-MM-DD or YYYY-MM-DD HH:MM:SS)
3. Review server logs for specific error messages
4. Ensure the service exists or service creation is not disabled

---

## Advanced Configuration

### Custom Email Template

To modify the confirmation email:

1. Go to **Settings → Technical → Email Templates**
2. Search for "Appointment Confirmation Email"
3. Edit the template:
   - **Subject:** Customize greeting
   - **Body:** Modify HTML content
   - **Email From:** Change sender address
4. Save changes
5. New emails use updated template

### Extending the Module

To add custom fields:

1. Edit relevant model file (e.g., `models/appointment.py`)
2. Add new field definition
3. Update corresponding view file (e.g., `views/appointment_view.xml`)
4. Add new field to the form/list view
5. Restart Odoo service
6. Update database schema

---

## Dependencies

- **base:** Core Odoo framework
- **website:** Website engine for public forms and pages

---

## Limitations and Future Enhancements

### Current Limitations
- Single staff member per appointment not enforced
- No automatic conflict detection for overlapping appointments
- No SMS notifications (email only)
- No payment integration

### Planned Enhancements
- Staff availability calendar
- Conflict detection and prevention
- SMS appointment reminders
- Online payment processing
- Appointment cancellation by customer
- Multi-timezone support
- Appointment rescheduling

---

## Performance Considerations

### Database Optimization
- Index appointments by customer_email and appointment_date
- Regular cleanup of old canceled appointments
- Archive completed appointments after 1 year

### Recommended Practices
- Limit public appointments form to authenticated users for high-traffic sites
- Use cron jobs to send reminders 24 hours before appointment
- Implement rate limiting on `/create_appointment` endpoint
- Cache service list on website pages

---

## Support and Contribution

### Getting Help
- Check logs: `Appointment Manager → Logs`
- Review email delivery status: `Settings → Technical → External Logs`
- Check model access: `Settings → Users & Companies → Groups`

### Reporting Issues
- Note the error message
- Check Odoo version compatibility
- Include the steps to reproduce

### Contributing
This is a custom module. For modifications:
1. Create a new branch for changes
2. Test thoroughly in development environment
3. Document all changes
4. Submit for code review

---

## License and Copyright

**Module Author:** Mohamed Hicham  
**Created:** 2026  
**Version:** 1.0

---

## Changelog

### Version 1.0 (Initial Release)
- Appointment booking system
- Service management
- Staff directory
- Email confirmation
- Website integration
- Basic reporting

---

## FAQ

### Q: Can customers cancel appointments?
**A:** Currently, only administrators can cancel appointments through the backend. Customer self-service cancellation can be added in future versions.

### Q: Is there a limit on number of appointments?
**A:** No technical limit. Performance depends on database and server resources.

### Q: Can I send SMS reminders?
**A:** Not in current version. Email-only notifications supported. SMS module can be integrated separately.

### Q: How do I backup appointment data?
**A:** Use standard Odoo database backup procedures. Export as CSV via list view if needed.

### Q: Can staff manage their own appointments?
**A:** Yes, if assigned to the appropriate user group with permissions.

---

## Contact

For issues, questions, or feature requests regarding this module, please contact the system administrator or module author.

**Last Updated:** March 2026  
**Status:** Active
