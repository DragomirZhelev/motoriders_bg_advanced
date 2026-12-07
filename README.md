# MotoRiders BG

MotoRiders BG is an advanced Django web application for motorcycle riders and motorcycle enthusiasts in Bulgaria.

The platform allows users to register accounts, create Rider profiles, organize and join motorcycle Rides, publish Ride Reviews, request roadside assistance, discover motorcycle Garages and their Services, submit Garage Reviews and ratings, and access RESTful API services.

The application uses PostgreSQL for relational data storage and Celery with Redis for asynchronous background processing.

The production application is deployed on Amazon Web Services using Amazon Lightsail.

---

# Features

## Authentication and User Accounts

- Custom Django user model based on `AbstractUser`
- User registration
- Mandatory and unique user email
- Django password validation
- User login and logout
- Authentication-aware navigation
- Private **My Profile** page for authenticated users
- Automatic assignment of newly registered users to the **Registered Users** group
- Automatic assignment to the **Riders** group after successful Rider profile creation
- Group-based permissions
- Permission checks using `PermissionRequiredMixin`
- Permission checks for function-based views using `permission_required`
- Owner-restricted editing and deletion
- Server-side ownership assignment

## User Groups

The application uses two Django Groups with distinct permissions.

### Registered Users

Newly registered accounts are automatically assigned to this group.

Registered Users can:

- Browse Riders
- Browse Rides and Ride Reviews
- Browse Road Assistance requests
- Browse Garages and Services
- Browse Garage Reviews
- Create a Rider profile
- Create and manage their own Garages
- Create and manage their own Garage Reviews

### Riders

When a registered user creates a Rider profile, the account is additionally assigned to the **Riders** group.

Riders receive additional permissions to:

- Manage their Rider profile
- Create and manage Rides
- Join and leave Planned Rides
- Create and manage Ride Reviews
- Create and manage Road Assistance requests

Group permissions determine whether a user may perform a category of operation, while owner-restricted querysets determine which specific objects that user may modify.

---

# Rider Profiles

- Create, view, edit, and delete Rider profiles
- One Rider profile per registered account
- Rider ownership assigned automatically to the authenticated `AppUser`
- Search Riders by:
  - First name
  - Last name
  - Nickname
- Store:
  - Nickname
  - City
  - Custom city or village
  - Motorcycle brand
  - Motorcycle model
  - Motorcycle type
  - Riding experience
  - Phone number
  - Optional profile photo
  - Optional biography
- Select Bulgarian cities from predefined choices
- Support a custom city or village when **Other** is selected
- Display Rider activity information
- Owner-only Rider editing and deletion
- Rider phone numbers must contain only digits and use between 7 and 15 digits
- Rider profile photos have a maximum file-size limit of 5 MB
- Profile-photo size restriction implemented as a reusable model-level validator

---

# Rides

- Create, view, edit, and delete motorcycle Rides
- Ride creation restricted to users with Rider permissions
- Ride organizer assigned automatically from the authenticated Rider
- Organizer cannot be selected manually from the form
- Rides can be edited only while their status is **Planned**
- Organizer-only Ride editing and deletion
- Search Rides by:
  - Title
  - Organizer information
  - Participant information
  - Meeting point
  - Destination
  - Road type
  - Road difficulty
  - Description
- Filter Rides by status
- Sort Rides by creation date
- Store:
  - Organizer
  - Meeting point
  - Starting city
  - Destination
  - Departure date and time
  - Estimated duration
  - Distance
  - Multiple road types
  - Road difficulty
  - Status
  - Maximum participant capacity
  - Description
- Display current participant count
- Display remaining participant capacity
- Custom template filters for Ride status presentation

## Ride Average Rating

Completed Rides can display an average overall rating calculated dynamically from their associated Ride Reviews.

The `Ride` model provides the `average_overall_rating_calculation()` method.

The method:

- Retrieves the Ride's related `RideReview` objects
- Uses Django ORM `Avg()` on their `overall_rating` values
- Returns the calculated average
- Returns no rating when the Ride has no Reviews

The average is not stored redundantly in the database.

For Completed Rides:

- Reviews available → average overall rating is displayed as a value out of 10
- No Reviews available → **No ratings yet** is displayed

Planned and Cancelled Rides do not display the average-rating section.

## Ride Participation

- Riders can join Planned Rides
- Riders can leave Planned Rides
- Rider identity is determined from the authenticated account
- Users cannot select another Rider when joining
- Organizer cannot join as a participant
- Duplicate participation is prevented
- Completed or Cancelled Rides cannot be joined
- Capacity limits are enforced
- Join and Leave operations are permission-protected

The Ride-participant relationship is implemented as a Many-to-Many relationship between `Ride` and `Rider`.

---

# Ride Reviews

- Create, view, edit, and delete Ride Reviews
- Reviewer assigned automatically from the authenticated Rider
- Reviewer cannot be selected manually
- Search by Ride title or reviewer information
- Reviews restricted to the Ride organizer and participating Riders
- Reviews allowed only for Rides with **Completed** status
- One Rider can review a particular Ride only once
- Duplicate Reviews prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Ride Review is created, its associated Ride cannot be changed during editing
- Rating fields include overall Ride experience, road conditions, scenery, and riding difficulty
- Custom template filters provide rating descriptions
- Overall ratings are used for the dynamic average displayed on Completed Ride details

---

# Road Assistance

- Create, view, edit, and delete Road Assistance requests
- Only Riders can create Help Requests
- Rider assigned automatically from the authenticated account
- Rider cannot be selected manually from the form
- Requests can be edited only while their status is **Open**
- Owner-only editing and deletion
- Store Rider, request title, issue description, urgency, location, and status
- Filter Help Requests by Open or Closed status

---

# Motorcycle Garages and Services

The `services` application provides a directory of motorcycle Garages and the Services they offer.

## Service Catalogue

`Service` is a database model containing a controlled catalogue of motorcycle workshop Services.

The initial catalogue is populated automatically using a Django data migration and includes:

- Brake Service
- Chain and Sprocket Service
- Clutch Repair and Replacement
- Cooling System Service
- Electrical Diagnostics and Repair
- Engine Diagnostics
- Engine Repair
- Fuel System and Injection Service
- Motorcycle Customization
- Motorcycle Transport and Recovery
- Oil and Filter Service
- Painting and Bodywork
- Suspension Service
- Transmission and Gearbox Repair
- Tyre Service

Garage owners select existing Services instead of entering arbitrary Service names.

## Garages

- Create, view, edit, and delete Garages
- Garage owner assigned automatically from the authenticated `AppUser`
- Owner cannot be selected manually
- Registered Users can create Garages
- Only the Garage owner can edit or delete a Garage
- Store Garage name, owner, description, Bulgarian city, address, phone number, email, and Services
- Garage city uses predefined Bulgarian city choices
- Garage phone numbers must contain only digits and use between 7 and 15 digits
- Search Garages by Garage name, city, and Service
- A Garage can offer multiple Services
- The same Service can be offered by multiple Garages

Garage and Service form the application's second major Many-to-Many relationship.

---

# Garage Reviews and Ratings

- Registered Users can submit Garage Reviews
- Reviewer assigned automatically from the authenticated `AppUser`
- Reviewer cannot be selected manually
- A Garage owner cannot review their own Garage
- One user can submit only one Review for a particular Garage
- Duplicate Reviews prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Garage Review is created, the associated Garage cannot be changed
- Other users can view Reviews but cannot modify them
- Ratings use a 1-to-5 scale
- Garage average rating calculated dynamically using Django ORM `Avg()`
- Average rating is not stored redundantly
- Custom template filter renders visual star ratings

---

# My Profile

Authenticated users have access to a private **My Profile** page.

For all Registered Users it can display:

- Account information
- Garages owned by the account
- Garage Reviews submitted by the account

For accounts with a Rider profile it additionally displays:

- Rider profile information
- Active Ride notifications
- Organized Rides
- Joined Rides
- Ride Reviews
- Road Assistance requests

## Ride Notifications

My Profile contains a dedicated **Ride Notifications** section.

Notifications are created asynchronously by the Celery Planned-Ride reminder task.

A Notification is displayed only when:

- it belongs to the authenticated `AppUser`
- the related Ride remains **Planned**
- the Ride's departure date is in the past
- Celery has processed the reminder
- `reminder_sent=True`

An overdue Ride therefore does not display a Notification until the Celery task processes it.

The organizer can follow the **View Ride** link directly to the relevant Ride.

If the departure date is moved into the future or the Ride becomes Completed or Cancelled, the Notification stops appearing.

The underlying Notification may remain stored, allowing Celery to update and reuse it if the Ride later becomes overdue again.

---

# Public and Private Sections

Anonymous visitors can browse:

- Rider profiles
- Rides
- Ride Reviews
- Road Assistance requests
- Garages
- Garage Reviews
- Privacy Policy
- Public REST API data

My Profile and its Ride Notifications are private.

Authentication and permissions are required for actions that modify application data.

User-interface controls are displayed according to the current user's permissions, while backend permission checks and owner-restricted querysets remain authoritative.

---

# Privacy Policy

MotoRiders BG includes a publicly accessible Privacy Policy at:

`/privacy-policy/`

The page explains:

- What personal information the application collects
- How that information is used
- How application data is stored
- How users can contact the project owner regarding their information

## Why the Privacy Policy Was Added

The Privacy Policy was introduced while attempting to configure external SMTP email delivery for the Celery Ride-reminder functionality using Mailjet.

The intended external email-reminder flow was:

**Celery Beat → Redis → Celery Worker → Django `send_mail()` → Mailjet SMTP → Registered User email**

During the Mailjet account and sender-verification process, a publicly accessible Privacy Policy was required to document how MotoRiders BG collects and uses registered users' email addresses.

For this reason, the Privacy Policy was implemented in the application, deployed publicly on AWS, and linked through the shared footer.

The external SMTP integration could not be completed for the final examination deployment because Mailjet required an authenticated custom sending domain with SPF/DKIM configuration. MotoRiders BG is a personal educational examination project deployed directly through an AWS Lightsail static public IP and does not use a custom domain.

As a result, external Mailjet SMTP delivery is not part of the final project deployment.

The Privacy Policy remains part of MotoRiders BG because it provides transparent information about the personal information collected by the application and how that information is used.

The absence of external SMTP delivery does not affect the implemented asynchronous Ride-reminder functionality. Celery, Redis, and Celery Beat continue to process reminders. The user-facing reminder is delivered through the internal My Profile Notification system, while Django's console email backend demonstrates the email-generation path without delivering messages externally.

## Implementation

The Privacy Policy uses:

- `PrivacyPolicyView` in `common/views.py`
- `templates/common/privacy-policy.html`
- URL registration in `common/urls.py`
- A shared-footer link

Because the footer is included through the application's base template, the Privacy Policy is accessible throughout the application and is not an orphan page.

The Privacy Policy is deployed on the AWS production version.

---

# Forms and Validation

The project implements validation at both form and model level.

Functionality includes:

- ModelForms
- Customized labels, help texts, placeholders, and widgets
- Custom validation messages
- Field-specific cleaning
- Cross-field validation with `clean()`
- Model-level validators
- Rider profile-photo maximum file-size validation of 5 MB
- Reusable phone-number validation
- Rider and Garage phone numbers limited to 7–15 digits
- Django authentication password validators
- CSRF protection for POST forms
- Disabled fields on deletion confirmation forms
- Disabled relationship fields where an existing Review must remain attached to its original Ride or Garage
- Dedicated delete confirmation pages
- Multiple-selection widgets for Many-to-Many relationships
- Server-controlled ownership fields

Sensitive ownership fields such as Rider owner, Ride organizer, Help Request Rider, Garage owner, and Review author are not exposed as user-selectable form fields.

---

# Database Architecture

The project uses **PostgreSQL**.

## Main Models

- `AppUser`
- `Rider`
- `Ride`
- `RideReview`
- `Notification`
- `HelpRequest`
- `Service`
- `Garage`
- `GarageReview`

`AppUser` and `Rider` form the custom user/profile architecture through a One-to-One relationship.

## Notification Model

`Notification` supports the asynchronous Ride-reminder feature and stores:

- The `AppUser` receiving the Notification
- The related `Ride`
- The Notification message

The Ride relationship uses a `OneToOneField`, ensuring that a particular Ride can have at most one internal reminder Notification.

## Many-to-One Relationships

Examples include:

- Rider → Rides
- Ride → Ride Reviews
- Rider → Ride Reviews
- Rider → Help Requests
- AppUser → Garages
- Garage → Garage Reviews
- AppUser → Garage Reviews
- AppUser → Ride Notifications

## One-to-One Relationships

- AppUser → Rider
- Ride → Notification

## Many-to-Many Relationships

### Ride Participants

- One Ride can contain multiple Riders
- One Rider can participate in multiple Rides

### Garage Services

- One Garage can offer multiple Services
- One Service can be offered by multiple Garages

---

# Groups and Permissions

Required Groups and permissions are created through Django data migrations.

Groups:

- **Registered Users**
- **Riders**

Authorization uses:

- `LoginRequiredMixin`
- `PermissionRequiredMixin`
- `permission_required`
- Group permissions
- Owner-restricted querysets

Permissions determine whether an account may perform an operation, while ownership filtering determines which objects that account may modify.

---

# Data Migrations

Custom Django data migrations create required initial application data:

- Motorcycle Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Garage Review permissions

Schema migrations maintain application model changes, including:

- Rider profile-photo validation metadata
- Rider and Garage phone-number constraints
- Ride reminder state
- Ride Notification model
- Ride estimated-duration field configuration

This makes required configuration and database structure reproducible across local, clean-install, evaluation, and production databases.

---

# RESTful API

The project uses **Django REST Framework**.

## Ride API

Public read-only endpoints:

- `GET /api/rides/`
- `GET /api/rides/<pk>/`

The Ride API uses:

- `RideSerializer`
- DRF generic API views
- `AllowAny`

## Garage API

Endpoints:

- `GET /api/garages/`
- `POST /api/garages/`
- `GET /api/garages/<pk>/`
- `PUT /api/garages/<pk>/`
- `PATCH /api/garages/<pk>/`
- `DELETE /api/garages/<pk>/`

The Garage API uses:

- `GarageSerializer`
- Nested Service serialization
- Service selection for write operations
- Dynamic average Garage rating
- `IsAuthenticatedOrReadOnly`
- Server-side owner assignment
- Owner-only update and deletion

Anonymous users can read Garage API data. Authentication is required for write operations.

The API functionality is covered by automated tests and has also been verified on AWS.

---

# Asynchronous Processing

MotoRiders BG uses **Celery with Redis** for asynchronous background processing.

## Planned Ride Reminder Task

The Celery task checks for Rides that:

- remain **Planned**
- have a departure date in the past
- have `reminder_sent=False`

For each matching Ride:

1. The organizer and associated `AppUser` are identified.
2. A reminder message is generated.
3. The existing internal `Notification` is updated, or one is created if necessary.
4. Django's email functionality generates the corresponding email message.
5. `reminder_sent` is set to `True`.

## Reminder Reset and Notification Lifecycle

When the organizer changes the Ride's departure date, `RideEditView` resets:

`reminder_sent=False`

This allows the same Ride to become eligible for later processing. An existing Notification is reused instead of duplicated.

The lifecycle has been manually verified:

1. An overdue Planned Ride is processed.
2. Its Notification becomes visible.
3. Its departure date is moved into the future.
4. The Notification disappears.
5. The departure date is changed back into the past.
6. The task processes the Ride again.
7. The existing Notification becomes visible again.

## Celery Beat

Celery Beat schedules the stale Planned-Ride check every:

- 3600 seconds
- 60 minutes
- 1 hour

No web request is required to initiate scheduled processing.

---

# Email Reminder Implementation

The Celery Ride-reminder task uses Django's `send_mail()` functionality.

In the final project configuration, **external SMTP delivery is not enabled**.

Django uses its console email backend, therefore:

- Celery executes the email-generation code asynchronously
- generated email content is written to Celery Worker output/logs
- no external email is delivered
- the internal My Profile Notification provides the completed user-facing reminder functionality

External SMTP delivery was investigated using Mailjet.

During the Mailjet configuration and compliance process, the application's sender address and public Privacy Policy were prepared as part of the attempted SMTP integration.

Mailjet's production setup required an authenticated custom sending domain with SPF/DKIM configuration. MotoRiders BG is an educational examination project deployed directly through an AWS Lightsail public IP and does not use a custom domain.

For that reason, external Mailjet SMTP delivery is not part of the final project.

The functional asynchronous production path is:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

The email-generation path is:

**Celery Worker → Django `send_mail()` → Console Email Backend → Celery Worker logs**

No Mailjet or other external SMTP credentials are required to install or run the project.

---

# Production Asynchronous Services

In production:

- Redis runs as a local Linux service
- Celery Worker runs as a `systemd` service
- Celery Beat runs as a separate `systemd` service
- Worker and Beat start automatically after instance reboot
- Redis listens locally rather than being publicly exposed

The background reminder task has been tested through the production Redis queue using Celery's `.delay()` method.

Production verification confirmed task queuing, Celery Worker execution, internal Notification creation, `reminder_sent` state changes, correct organizer-specific display, Ride linking, and Notification removal after correcting the Ride's departure date.

---

# Automated Tests

MotoRiders BG includes **26 automated Django tests**.

The test suite covers representative functionality across:

- Custom validators
- Form validation
- Model logic
- Authentication and user-related views
- Group assignment
- Rider functionality
- Ride participation restrictions
- Road Assistance restrictions
- Garage Review business rules
- Celery reminder logic
- Ride REST API
- Garage REST API

Examples include tests for name and phone validation, Rider image validation, Rider location rules, Ride departure validation, Ride average rating, registration and Group assignment, authentication protection, Ride join restrictions, Road Assistance restrictions, Garage Review rules, asynchronous reminder behavior, and REST API functionality.

Run:

`python manage.py test`

The final suite contains **26 tests and passes successfully**.

---

# Templates and Frontend

The project uses:

- Shared base template
- Template inheritance
- Shared navigation and footer
- Reusable card templates
- Django built-in template tags and filters
- Custom template tags and filters
- Garage star-rating filter
- Public Privacy Policy page
- Ride Notifications section in My Profile
- Responsive Bootstrap layout
- Dark motorcycle-themed interface

Custom error pages:

- 400 Bad Request
- 403 Permission Denied
- 404 Page Not Found
- 500 Internal Server Error

Dedicated delete-confirmation pages are included for Rider, Ride, Ride Review, Help Request, Garage, and Garage Review.

---

# Technologies

- Python
- Django 6.1.4
- Django REST Framework 3.18.3
- PostgreSQL
- Celery
- Redis
- Gunicorn
- Nginx
- Amazon Lightsail
- Ubuntu 24.04 LTS
- HTML
- CSS
- Bootstrap 5
- Django Template Language
- Django ORM
- Pillow
- python-dotenv
- psycopg

Exact package versions are available in `requirements.txt`.

---

# Project Structure

`motoriders_bg_advanced/`

- `motoriders_bg/` – Project settings, Celery configuration, and root URLs
- `accounts/` – Custom AppUser, authentication, Groups, and My Profile
- `common/` – Shared choices, validators, mixins, Home page, and Privacy Policy
- `riders/` – Rider profiles
- `rides/` – Rides, Ride Reviews, participation, Notifications, API, and Celery tasks
- `assistance/` – Road Assistance requests
- `services/` – Service catalogue, Garages, Garage Reviews, and Garage API
- `templates/` – Application templates and reusable partials
- `media/` – Uploaded files during local development
- `manage.py`
- `requirements.txt`
- `.env.example`
- `README.md`

Generated deployment/static output, runtime Celery schedule files, local `.env`, and local media uploads are excluded from version control where appropriate.

---

# Installation

## Clone the Repository

`git clone https://github.com/DragomirZhelev/motoriders_bg_advanced`

`cd motoriders_bg_advanced`

## Create a Virtual Environment

Windows:

`py -m venv .venv`

On systems where `python` is available globally:

`python -m venv .venv`

## Activate the Virtual Environment

Windows PowerShell:

`.\.venv\Scripts\Activate.ps1`

Windows Command Prompt:

`.venv\Scripts\activate`

macOS/Linux:

`source .venv/bin/activate`

## Install Dependencies

`python -m pip install -r requirements.txt`

## Configure Environment Variables

Copy `.env.example` to `.env` and replace the example values.

Required configuration:

- `SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `DEBUG`
- `ALLOWED_HOSTS`

Celery additionally uses:

- `CELERY_BROKER_URL`

Typical local values:

`DEBUG=True`

`ALLOWED_HOSTS=127.0.0.1,localhost`

`CELERY_BROKER_URL=redis://localhost:6379/0`

The real `.env` file is excluded from version control.

## Configure PostgreSQL

Create an empty PostgreSQL database and provide its connection details through `.env`.

The application uses:

`django.db.backends.postgresql`

## Apply Migrations

`python manage.py migrate`

Migrations create both the database structure and required initial application data, including:

- Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Notification model

## Optional: Create a Superuser

`python manage.py createsuperuser`

## Start Redis

Redis is required when exercising the asynchronous Celery functionality.

Default broker:

`redis://localhost:6379/0`

## Start Celery Worker and Beat

Start Celery Worker from the project root with the virtual environment activated.

Run Celery Beat as a separate process to schedule the Planned-Ride reminder task.

## Start Django

`python manage.py runserver`

Open:

`http://127.0.0.1:8000/`

---

# Clean-Install Verification

The GitHub repository has been verified using a completely separate fresh installation:

1. Repository cloned from GitHub into a new directory
2. New Python virtual environment created
3. Dependencies installed exclusively from `requirements.txt`
4. `.env` created from `.env.example`
5. New empty PostgreSQL database created
6. All migrations applied successfully
7. Initial Services, Groups, and permissions created successfully
8. `python manage.py check` completed without issues
9. `python manage.py runserver` started successfully
10. Application home page loaded successfully

This confirms that the repository can be installed and started independently from a fresh clone.

---

# Static and Media Files

## Static Files

Django uses:

`STATIC_URL = 'static/'`

`STATIC_ROOT = BASE_DIR / 'staticfiles'`

Production static files are collected using:

`python manage.py collectstatic --noinput`

and served by Nginx.

## Media Files

Rider profile images are stored under `MEDIA_ROOT`.

During local development Django serves media with `DEBUG=True`.

Production media files are stored on the Lightsail instance and served by Nginx.

Production media upload and display have been verified.

---

# Environment Variables and Credentials

Environment-specific values are loaded using `python-dotenv`.

The project supports:

- `SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `CELERY_BROKER_URL`
- `DEBUG`
- `ALLOWED_HOSTS`

`.env.example` documents safe example values.

The real `.env` is excluded through `.gitignore` and must not be committed.

---

# Production Deployment

MotoRiders BG is deployed on **Amazon Web Services using Amazon Lightsail**.

## Production URL

`http://3.125.133.34`

A static public IPv4 address is attached to the instance.

## Production Server

- Ubuntu 24.04 LTS
- General Purpose Lightsail instance
- 2 GB RAM
- 2 vCPUs
- 60 GB SSD
- Frankfurt AWS Region
- Static public IPv4

## Production Architecture

Web requests:

**Browser → Nginx → Gunicorn → Django → PostgreSQL**

Asynchronous processing:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

Email generation:

**Celery Worker → Django Email → Console Email Backend → Celery Worker logs**

Django, Gunicorn, Nginx, PostgreSQL, Redis, Celery Worker, and Celery Beat run on the same Lightsail instance.

## Production Services

Enabled Linux services:

- `nginx`
- `gunicorn`
- `postgresql`
- `redis-server`
- `celery`
- `celerybeat`

Gunicorn serves Django internally on `127.0.0.1:8000`.

Nginx receives public HTTP traffic on port 80.

Redis listens on `127.0.0.1:6379` and is not publicly exposed.

## Automatic Recovery

All six production services have been verified after a full Lightsail reboot.

Nginx, Gunicorn, PostgreSQL, Redis, Celery Worker, and Celery Beat returned to active state, and MotoRiders BG became publicly available without manual application-service restarts.

## Production Database

Production uses PostgreSQL on the Lightsail server.

Connection values are supplied through the production `.env`.

All application schema and data migrations have been applied successfully.

## Production Functionality Verified

The deployed version has been manually verified for:

- Public home page and responsive styling
- Registration and login
- Private My Profile
- Rider creation
- Profile-photo upload and media display
- Ride creation and display
- Garage creation and Service selection
- Road Assistance
- Ride and Garage APIs
- Custom error handling
- PostgreSQL writes
- Redis
- Celery Worker
- Celery Beat
- queued task execution with `.delay()`
- Ride Notification creation and visibility
- `reminder_sent` state changes
- automatic service recovery after reboot

---

# Updating Production

Changes are committed and pushed to the public GitHub repository.

The production server is synchronized with the GitHub `main` branch using:

`git pull origin main`

If dependencies changed:

`python -m pip install -r requirements.txt`

If migrations changed:

`python manage.py migrate`

If static assets changed:

`python manage.py collectstatic --noinput`

After Python application-code changes:

`sudo systemctl restart gunicorn celery celerybeat`

Nginx is reloaded when its configuration changes:

`sudo systemctl reload nginx`

---

# HTTPS

The Lightsail firewall permits HTTPS traffic on TCP port 443.

MotoRiders BG does not use a custom domain or trusted TLS certificate.

The evaluation deployment therefore uses its public HTTP URL.

---

# Main Routes

- `/` – Home
- `/accounts/register/` – Registration
- `/accounts/login/` – Login
- `/accounts/my-profile/` – Private My Profile and Ride Notifications
- `/riders/list/` – Riders
- `/rides/list/` – Rides
- `/rides/ride-review/list/` – Ride Reviews
- `/assistance/list/` – Road Assistance
- `/services/garage/list/` – Garages
- `/services/garage-review/list/` – Garage Reviews
- `/privacy-policy/` – Public Privacy Policy
- `/api/rides/` – Ride API
- `/api/garages/` – Garage API

---

# Security and Ownership

The application uses multiple authorization and data-protection layers:

- Authentication
- Group permissions
- Owner-restricted querysets
- Server-side ownership assignment
- Review relationship protection
- CSRF protection
- Django ORM database access
- Django template auto-escaping
- Database uniqueness constraints
- Private My Profile protected by `LoginRequiredMixin`
- Environment-based database credentials and Django secret key
- Environment-configurable `DEBUG` and `ALLOWED_HOSTS`
- `DEBUG=False` in production
- Redis bound to localhost
- PostgreSQL not exposed as a public application endpoint
- Public Privacy Policy
- 5 MB Rider profile-upload validation

---

# Final Project Status

MotoRiders BG is fully implemented, tested, reproducibly installable, and deployed.

The final project includes:

- Custom authentication
- User Groups and permissions
- Rider profiles
- Rides and participation
- Ride Reviews and dynamic ratings
- Road Assistance
- Motorcycle Service catalogue
- Garages and Garage Reviews
- PostgreSQL
- Environment-variable configuration
- My Profile
- Internal asynchronous Ride Notifications
- Django 6.1.4
- Django REST Framework 3.18.3
- Ride and Garage REST APIs
- Celery and Redis asynchronous processing
- Celery Beat hourly scheduling
- Console-generated email reminders
- 26 automated tests
- Custom error pages
- Public Privacy Policy
- Reproducible data migrations
- Successful fresh-clone verification
- Gunicorn and Nginx
- AWS Lightsail deployment
- Production PostgreSQL
- Production static/media serving
- Persistent Redis/Celery services
- Automatic service recovery
- GitHub-to-production synchronization workflow

External SMTP email delivery is not part of the final deployment because the investigated Mailjet configuration required a custom authenticated sending domain with SPF/DKIM.

The Privacy Policy was introduced during that Mailjet integration attempt and remains as a public explanation of how MotoRiders BG collects and uses personal information.

The asynchronous Ride-reminder functionality is fully implemented through the internal Notification system, while Django's console email backend demonstrates the email-generation path.

---

# Author

Dragomir Zhelev