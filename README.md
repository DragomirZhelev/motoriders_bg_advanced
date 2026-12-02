# MotoRiders BG

MotoRiders BG is an advanced Django web application for motorcycle riders and motorcycle enthusiasts in Bulgaria.

The platform allows users to register accounts, create Rider profiles, organize and join motorcycle rides, publish Ride Reviews, request roadside assistance, discover motorcycle garages and services, submit Garage Reviews and ratings, and access RESTful API services.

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

Registered users can:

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

Group permissions determine whether a user may perform a category of operation, while view querysets additionally enforce ownership of individual objects.

---

# Rider Profiles

- Create, view, edit, and delete Rider profiles
- One Rider profile per registered account
- Rider ownership is assigned automatically to the authenticated `AppUser`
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
- The profile photo size restriction is implemented as a reusable model-level validator

---

# Rides

- Create, view, edit, and delete motorcycle Rides
- Only users with Rider permissions can create Rides
- Ride organizer is assigned automatically from the authenticated Rider
- Organizer cannot be selected manually from the form
- Rides can be edited only while their status is **Planned**
- Owner-only Ride editing and deletion
- Search Rides by:
  - Title
  - Organizer first name
  - Organizer last name
  - Organizer nickname
  - Participant first name
  - Participant last name
  - Participant nickname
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

1. Retrieves the Ride's related `RideReview` objects.
2. Uses Django ORM `Avg()` on their `overall_rating` values.
3. Returns the calculated average.
4. Returns no rating when the Ride has no Reviews.

The average is not stored redundantly in the database.

For Completed Rides:

- Reviews available → average overall rating is displayed as a value out of 10.
- No Reviews available → **No ratings yet** is displayed.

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
- Reviewer is assigned automatically from the authenticated Rider
- Reviewer cannot be selected manually
- Search by Ride title or reviewer information
- Reviews are restricted to:
  - The Ride organizer
  - Riders who participated in the Ride
- Reviews are allowed only for Rides with **Completed** status
- One Rider can review a particular Ride only once
- Duplicate Reviews are prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Ride Review is created, the associated Ride cannot be changed during editing
- Rating fields include:
  - Overall Ride experience
  - Road conditions
  - Scenery
  - Riding difficulty
- Custom template filters provide rating descriptions
- Overall Ride Review ratings are used for the dynamic average rating displayed on Completed Ride details

---

# Road Assistance

- Create, view, edit, and delete Road Assistance requests
- Only Riders can create Help Requests
- Rider is assigned automatically from the authenticated account
- Rider cannot be selected manually from the form
- Requests can be edited only while their status is **Open**
- Owner-only editing and deletion
- Store:
  - Rider
  - Request title
  - Issue description
  - Urgency
  - Location
  - Status
- Filter Help Requests by Open or Closed status

---

# Motorcycle Garages and Services

The `services` application provides a directory of motorcycle garages and the Services they offer.

## Service Catalogue

`Service` is a database model containing a controlled catalogue of motorcycle workshop Services.

The initial catalogue is populated automatically using a Django data migration and includes Services such as:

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
- Garage owner is automatically assigned from the authenticated `AppUser`
- Owner cannot be selected manually
- Registered users can create Garages
- Only the Garage owner can edit or delete a Garage
- Store:
  - Garage name
  - Owner
  - Description
  - Bulgarian city
  - Address
  - Phone number
  - Email
  - Services offered
- Garage city uses predefined Bulgarian city choices
- Garage phone numbers must contain only digits and use between 7 and 15 digits
- Search Garages by:
  - Garage name
  - City
  - Service name
- A Garage can offer multiple Services
- The same Service can be offered by multiple Garages

Garage and Service form the application's second major Many-to-Many relationship.

---

# Garage Reviews and Ratings

- Any registered user can submit a Garage Review
- Reviewer is assigned automatically from the authenticated `AppUser`
- Reviewer cannot be selected manually
- A Garage owner cannot review their own Garage
- One user can submit only one Review for a particular Garage
- Duplicate Reviews are prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Garage Review is created, the associated Garage cannot be changed during editing
- Other users can view Reviews but cannot modify them
- Ratings use a 1-to-5 scale
- Garage average rating is calculated dynamically using Django ORM `Avg()`
- Average rating is not stored redundantly in the database
- Average rating is displayed numerically
- A custom template filter renders visual star ratings
- Bootstrap styling displays the stars in a highlighted color

---

# My Profile

Authenticated users have access to a private **My Profile** page.

The page uses the currently authenticated `AppUser` and existing reverse model relationships.

For all registered users it can display:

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

Notifications are created asynchronously by the existing Celery Planned-Ride reminder task.

A notification is displayed only when all of the following conditions are true:

- The notification belongs to the currently authenticated `AppUser`.
- The related Ride still has status **Planned**.
- The related Ride's departure date is already in the past.
- Celery has processed the reminder and the Ride's `reminder_sent` field is `True`.

This means that simply having an overdue Ride is not enough to display a message. The asynchronous Celery task must process the Ride first.

When a notification is displayed, the organizer can follow its **View Ride** link directly to the relevant Ride.

If the organizer:

- Changes the departure date into the future
- Changes the Ride status to Completed
- Changes the Ride status to Cancelled

the notification stops appearing in My Profile.

The underlying Notification may remain stored, allowing Celery to update and reuse the existing reminder if the same Ride later becomes overdue again.

The My Profile sections use lightweight Bootstrap borders, spacing, and rounded containers to improve visual separation while preserving the application's existing color scheme.

---

# Public and Private Sections

Anonymous visitors can browse public application content, including:

- Rider profiles
- Rides
- Ride Reviews
- Road Assistance requests
- Garages
- Garage Reviews
- Privacy Policy

My Profile and its Ride notifications are private and accessible only to the authenticated account.

Authentication and permissions are required for actions that modify application data.

User-interface controls are displayed according to the current user's permissions. Backend permission checks and owner-restricted querysets remain in place even when action buttons are hidden.

---

# Privacy Policy

MotoRiders BG includes a publicly accessible Privacy Policy page at:

`/privacy-policy/`

The page explains:

- What personal information the application collects
- How that information is used
- How application data is stored
- How users can contact the project owner regarding their information

## Purpose of the Privacy Policy

The Privacy Policy was added specifically to support **Mailjet account activation and sender verification** during the configuration of real SMTP email delivery for the application's Celery reminder functionality.

Mailjet requested a publicly accessible privacy-policy URL as part of its account verification process.

The application collects email addresses directly from registered users and uses them for account functionality and transactional notifications relating to motorcycle rides they organize.

The Privacy Policy helps document this data usage and provides information about how users can contact the project owner.

## Implementation

The Privacy Policy uses:

- `PrivacyPolicyView` in `common/views.py`
- `templates/common/privacy-policy.html`
- URL registration in `common/urls.py`
- A navigation link in the shared footer

Because the footer is included through the application's base template, the Privacy Policy is accessible from every page.

This also ensures compliance with the project's requirement to avoid orphan pages.

No additional database models were required specifically for the Privacy Policy.

The Privacy Policy has been deployed and verified on the AWS production version.

---

# Forms and Validation

The project includes extensive Django form and model validation:

- ModelForms
- Customized labels
- Help texts
- Placeholders
- Widgets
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

The project also uses Django's standard password validators:

- `UserAttributeSimilarityValidator`
- `MinimumLengthValidator`
- `CommonPasswordValidator`
- `NumericPasswordValidator`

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

`Notification` supports the asynchronous Ride-reminder feature.

It stores:

- The `AppUser` receiving the notification
- The related `Ride`
- The notification message

The Ride relationship uses a `OneToOneField`, ensuring that a particular Ride can have at most one internal reminder notification.

One `AppUser` can receive notifications for multiple Rides.

## Many-to-One Relationships

Examples include:

- One Rider can organize many Rides
- One Ride can have many Ride Reviews
- One Rider can write many Ride Reviews
- One Rider can create many Help Requests
- One AppUser can own many Garages
- One Garage can receive many Garage Reviews
- One AppUser can write many Garage Reviews
- One AppUser can receive multiple Ride Notifications

## One-to-One Relationships

Examples include:

- One AppUser can have one Rider profile
- One Ride can have one internal Ride Notification

## Many-to-Many Relationships

### Ride Participants

- One Ride can contain multiple Riders
- One Rider can participate in multiple Rides

### Garage Services

- One Garage can offer multiple Services
- One Service can be offered by multiple Garages

---

# Groups and Permissions

Required application Groups and permissions are created through Django data migrations.

Current Groups:

- **Registered Users**
- **Riders**

The application uses:

- `LoginRequiredMixin`
- `PermissionRequiredMixin`
- `permission_required`
- Group permissions
- Owner-restricted QuerySets

Permissions determine whether an account may perform an operation, while ownership filtering determines which specific objects the account may modify.

---

# Data Migrations

The project uses custom Django data migrations for required initial application data.

These migrations create:

- Initial motorcycle Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Updated Garage Review permissions

Regular schema migrations additionally maintain changes to model structure and validation metadata, including:

- Rider profile-photo validation
- Rider phone-number constraints
- Garage phone-number constraints
- Ride reminder state
- Ride Notification model

This makes required application configuration and database structure reproducible across local, evaluator, and production databases.

---

# RESTful API

The project uses **Django REST Framework** to provide RESTful API functionality.

## Ride API

Public read-only Ride API endpoints provide serialized Ride information.

Endpoints:

- `GET /api/rides/`
- `GET /api/rides/<pk>/`

The Ride API uses:

- `RideSerializer`
- DRF generic API views
- `AllowAny`
- Read-only access

## Garage API

The Garage API provides list, create, retrieve, update, and delete operations.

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
- Dynamically calculated average Garage rating
- `IsAuthenticatedOrReadOnly`
- Server-side owner assignment
- Owner-only update and deletion

Anonymous users can read Garage API data. Authentication is required for write operations.

Both Ride and Garage list API endpoints have been verified on the deployed AWS version.

---

# Asynchronous Processing

MotoRiders BG uses **Celery** with **Redis** for asynchronous background processing.

## Planned Ride Reminder Task

The application contains a Celery task that checks for Rides that:

- Still have status **Planned**
- Have a departure date and time in the past
- Have `reminder_sent=False`

When a matching Ride is found:

1. The Ride organizer is identified.
2. The organizer's authenticated `AppUser` is retrieved.
3. The organizer's email address and full name are retrieved.
4. The reminder message is generated.
5. The task checks whether the Ride already has an internal `Notification`.
6. If no Notification exists, a new Notification is created for the organizer.
7. If a Notification already exists, its message is updated so that it reflects the current Ride departure date.
8. Django's email functionality generates the corresponding email reminder.
9. The Ride's `reminder_sent` flag is set to `True`.

The same message therefore supports both:

- The fully functional internal My Profile Ride notification
- The existing email-reminder mechanism

External SMTP delivery can be enabled separately without replacing the internal notification system.

## Reminder Reset

If the Ride organizer changes the Ride's departure date, `RideEditView` resets:

`reminder_sent=False`

This allows the same Ride to become eligible for future asynchronous processing when appropriate.

An existing internal Notification is reused rather than duplicated.

## Internal Notification Lifecycle

Example lifecycle:

1. Ride status is Planned.
2. Departure date passes.
3. `reminder_sent` remains False until the scheduled Celery task processes the Ride.
4. Before Celery processing, My Profile does not display a reminder.
5. Celery processes the Ride.
6. Notification is created or updated.
7. `reminder_sent=True`.
8. My Profile displays the reminder to the Ride organizer.
9. Organizer changes the Ride departure date into the future.
10. `RideEditView` resets `reminder_sent=False`.
11. My Profile immediately stops displaying the reminder.
12. If the Ride later becomes overdue again, Celery can update and reactivate the existing Notification.

## Celery Beat

Celery Beat schedules the stale Planned-Ride check automatically every hour:

- `3600` seconds
- 60 minutes
- 1 hour

This means an overdue Planned Ride is normally processed during the next hourly scheduled task execution.

No web request is required to initiate the background processing.

---

# Production Asynchronous Services

In production:

- Redis runs as a local Linux service.
- Celery Worker runs as a `systemd` service.
- Celery Beat runs as a separate `systemd` service.
- Celery Worker and Beat are enabled to start automatically after an instance reboot.
- Redis listens locally rather than being publicly exposed.

The production asynchronous path is:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

The email path remains:

**Celery Worker → Django Email → configured email backend**

## Production Celery and Notification Verification

The background reminder task has been tested through the actual production Redis queue using Celery's `.delay()` method.

The production test confirmed:

- Production Ride was Planned.
- Production Ride had a departure date in the past.
- `reminder_sent=False`.
- No internal Notification existed initially.
- No Ride notification was visible in My Profile before Celery processing.
- `.delay()` successfully queued the task through Redis.
- The production Celery Worker processed the task.
- A Notification was created for the correct Ride organizer.
- `reminder_sent` changed to `True`.
- Refreshing My Profile displayed the internal Ride notification.
- The notification linked back to the relevant Ride.
- Changing the Ride's departure date into the future removed the notification from My Profile.
- Gunicorn, Celery Worker, and Celery Beat remained active after deployment.

This demonstrates an observable user-facing result generated by the application's asynchronous production infrastructure.

---

# Mailjet SMTP Integration

## Purpose

MotoRiders BG is being evaluated for **Mailjet SMTP** integration to enable external delivery of the existing email reminder.

The intended email flow is:

**Celery Beat → Redis → Celery Worker → Django Email → Mailjet SMTP → Registered User**

The application sender currently intended for the integration is:

`motoridersbgadvanced@gmail.com`

The recipient address is determined dynamically from the Ride organizer's `AppUser.email` field.

## Current Mailjet Status

A Mailjet Free account has been created for MotoRiders BG.

Completed:

- Mailjet account created
- Application sender address registered
- Sender address marked Active
- Transactional email use case documented
- Public Privacy Policy implemented
- Privacy Policy deployed on AWS
- Registration URL provided to Mailjet
- Expected message volume documented
- Transactional reminder workflow documented
- Sample email provided to Mailjet
- Mailjet compliance correspondence in progress

Mailjet has recommended use of a custom sending domain with SPF/DKIM authentication.

MotoRiders BG currently uses a Gmail sender address and does not own a custom sending domain because the application is a personal educational examination project rather than a commercial email platform.

The application sends only transactional Ride reminders and does not send:

- Marketing campaigns
- Newsletters
- Promotional email
- Purchased lists
- Imported mailing lists
- Bulk mail

Mailjet account/compliance approval for external SMTP sending remains pending.

## SMTP Independence

The application no longer depends on external SMTP delivery for its primary asynchronous user-facing reminder functionality.

The internal Notification system is fully functional regardless of Mailjet approval.

If SMTP is approved later, the existing `send_mail()` functionality can continue alongside the internal notification system.

SMTP credentials, if introduced, will be stored in environment variables and will not be committed to GitHub.

---

# Templates and Frontend

The project uses:

- Shared base template
- Template inheritance
- Shared navigation
- Shared footer
- Reusable card templates
- Django built-in template tags and filters
- Custom template tags
- Custom template filters
- Custom Garage star-rating filter
- Public Privacy Policy page
- Privacy Policy link in the shared footer
- Ride Notifications section in My Profile
- Improved visual separation of My Profile sections
- Consistent Bootstrap styling for delete confirmation pages
- Custom error pages:
  - 400 Bad Request
  - 403 Permission Denied
  - 404 Page Not Found
  - 500 Internal Server Error
- Bootstrap 5 styling
- Dark motorcycle-themed interface

Delete confirmation pages use consistent Bootstrap styling for:

- Rider
- Ride
- Ride Review
- Help Request
- Garage
- Garage Review

---

# Technologies

- Python
- Django
- Django REST Framework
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

Mailjet SMTP integration remains optional/pending.

Exact Python dependency versions are available in `requirements.txt`.

---

# Project Structure

`motoriders_bg_advanced/`

- `motoriders_bg/` - Project settings, Celery configuration, and root URLs
- `accounts/` - Custom AppUser, authentication, Groups, and My Profile
- `common/` - Shared choices, validators, mixins, home page, and Privacy Policy view
- `riders/` - Rider profiles
- `rides/` - Rides, Ride Reviews, Ride participation, Ride Notifications, Ride API, and Celery tasks
- `assistance/` - Road Assistance requests
- `services/` - Service catalogue, Garages, Garage Reviews, and Garage API
- `templates/` - Application templates, Privacy Policy, and reusable partials
- `media/` - Uploaded files during local development
- `staticfiles/` - Generated collected static files; excluded from version control
- `manage.py`
- `requirements.txt`
- `.env.example`
- `README.md`

---

# Installation

## 1. Clone the repository

`git clone https://github.com/DragomirZhelev/motoriders_bg_advanced`

`cd motoriders_bg_advanced`

## 2. Create a virtual environment

Windows:

`py -m venv .venv`

On systems where `python` is available globally:

`python -m venv .venv`

## 3. Activate the virtual environment

Windows PowerShell:

`.\.venv\Scripts\Activate.ps1`

Windows Command Prompt:

`.venv\Scripts\activate`

macOS/Linux:

`source .venv/bin/activate`

## 4. Install dependencies

`python -m pip install -r requirements.txt`

## 5. Configure environment variables

Create a `.env` file in the project root.

A safe example configuration is provided in:

`.env.example`

Required configuration includes:

- `SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `DEBUG`
- `ALLOWED_HOSTS`

Celery/Redis configuration can additionally use:

- `CELERY_BROKER_URL`

A typical local `.env` configuration uses:

- `DEBUG=True`
- `ALLOWED_HOSTS=127.0.0.1,localhost`
- `CELERY_BROKER_URL=redis://localhost:6379/0`

Production uses:

- `DEBUG=False`
- The deployed application's host in `ALLOWED_HOSTS`
- Production PostgreSQL credentials
- The production Django secret key

The real `.env` file is excluded from version control and must not be committed.

## 6. Configure PostgreSQL

Create a PostgreSQL database and provide its connection information through `.env`.

The application is configured to use:

`django.db.backends.postgresql`

## 7. Apply migrations

`python manage.py migrate`

Migrations create the database structure and required initial application data, including:

- Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Notification model

## 8. Optional: create a superuser

`python manage.py createsuperuser`

## 9. Start Redis

For local asynchronous task processing, Redis must be running and accessible through the configured `CELERY_BROKER_URL`.

The default local broker configuration is:

`redis://localhost:6379/0`

## 10. Start the Celery Worker

From the project root and with the virtual environment activated, start the Celery Worker.

The worker executes queued asynchronous tasks, including Ride reminder processing.

## 11. Start Celery Beat

Start Celery Beat as a separate process.

Celery Beat schedules the Planned-Ride reminder task every hour.

## 12. Start the Django development server

`python manage.py runserver`

## 13. Open the local application

`http://127.0.0.1:8000/`

---

# Static and Media Files

## Static Files

Django uses:

`STATIC_URL = 'static/'`

and:

`STATIC_ROOT = BASE_DIR / 'staticfiles'`

`staticfiles/` is generated deployment output and is excluded from version control.

In production, static files are collected using:

`python manage.py collectstatic --noinput`

Nginx serves the collected static files directly.

The production application's Bootstrap/dark MotoRiders styling has been verified after deployment.

## Media Files

Uploaded Rider profile images are stored under the configured `MEDIA_ROOT`.

During local development Django can serve media files while `DEBUG=True`.

In the current production deployment, uploaded media files are stored on the Lightsail instance under the application's `media/` directory and served by Nginx.

Production media upload and display have been verified using an uploaded Rider profile photo.

Rider profile images are additionally protected by a 5 MB model-level file-size validator.

---

# Environment Variables and Credentials

Sensitive and environment-specific values are loaded from environment variables using `python-dotenv`.

The `.env` file is excluded through `.gitignore` and must not be committed.

The project currently supports environment-specific values for:

- `SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `CELERY_BROKER_URL`
- `DEBUG`
- `ALLOWED_HOSTS`

Additional email-related environment variables will be introduced only if external SMTP integration is completed.

This allows local and production environments to use different credentials, hosts, debug settings, and service locations without modifying application source code.

See `.env.example` for the expected variable names and safe example values.

---

# Runtime Files

Celery Beat generates a runtime schedule file named:

`celerybeat-schedule`

This file is excluded from version control through `.gitignore`.

The generated `staticfiles/` directory and local `media/` uploads are also excluded from version control.

---

# Production Deployment

MotoRiders BG is deployed on **Amazon Web Services (AWS)** using an **Amazon Lightsail** Ubuntu instance.

## Deployed Application

Production URL:

**http://3.125.133.34**

A Lightsail static IPv4 address is attached to the instance so the production address remains stable if the server is stopped, started, or rebooted.

## Production Server

Current Lightsail configuration:

- Ubuntu 24.04 LTS
- General Purpose instance
- 2 GB RAM
- 2 vCPUs
- 60 GB SSD
- Frankfurt AWS Region
- Dual-stack networking
- Static public IPv4 address

## Production Architecture

The main web request flow is:

**Browser → Nginx → Gunicorn → Django → PostgreSQL**

The asynchronous notification flow is:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

The optional external email path is:

**Celery Worker → Django Email → configured email backend**

The current deployment keeps Django, Gunicorn, Nginx, PostgreSQL, Redis, Celery Worker, and Celery Beat on the same Lightsail instance.

This architecture keeps the deployment simple and appropriate for the current application workload.

## Production Services

The following Linux services are configured and enabled:

- `nginx`
- `gunicorn`
- `postgresql`
- `redis-server`
- `celery`
- `celerybeat`

Gunicorn runs Django using two worker processes and listens internally on `127.0.0.1:8000`.

Nginx receives public HTTP traffic on port 80 and forwards application requests to Gunicorn.

Redis listens locally on `127.0.0.1:6379` and is not publicly exposed.

## Automatic Recovery

All six production services have been verified after a full Lightsail instance reboot.

After the reboot:

- Nginx returned to `active`
- Gunicorn returned to `active`
- PostgreSQL returned to `active`
- Redis returned to `active`
- Celery Worker returned to `active`
- Celery Beat returned to `active`

The public MotoRiders BG home page also became available again without manually restarting application services.

## Production Database

Production uses PostgreSQL running on the Lightsail server.

Database connection values are supplied through the production `.env` file rather than being hardcoded in the repository.

All Django migrations and custom data migrations have been successfully applied to the production database.

These include:

- Application database structure
- Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Garage Review permissions
- Ride reminder state
- Rider image-size validation metadata
- Rider and Garage phone-number field updates
- Ride Notification model

## Production Functionality Verified

The deployed version has been manually verified for:

- Public home page
- Responsive application styling
- User registration
- User login
- Private My Profile page
- Rider creation
- Rider profile-photo upload
- Media-file display
- Ride creation
- Ride list/detail display
- Garage creation and selected Services
- Road Assistance request creation
- Public Ride API
- Public Garage API
- Custom 404 page
- Production PostgreSQL writes
- Redis availability
- Celery Worker startup
- Celery task registration
- Celery Beat startup and scheduling
- Queued Celery task execution through `.delay()`
- Reminder email generation through the console backend
- Internal Ride Notification creation
- Notification visibility only after Celery processing
- Correct organizer-specific notification display
- Notification link back to the relevant Ride
- Notification disappearance after moving departure into the future
- Successful `reminder_sent` state transitions
- Recovery after server reboot

## Updating Production

Development continues locally in PyCharm.

Changes are committed and pushed to the public GitHub repository.

The production server is synchronized with the GitHub `main` branch by running:

`git pull origin main`

If `requirements.txt` changed:

`python -m pip install -r requirements.txt`

If database migrations changed:

`python manage.py migrate`

If static assets changed:

`python manage.py collectstatic --noinput`

After application-code changes, the relevant services are restarted:

`sudo systemctl restart gunicorn celery celerybeat`

Nginx is reloaded when its configuration changes:

`sudo systemctl reload nginx`

This workflow has been repeatedly verified during production updates.

## HTTPS

The Lightsail firewall currently permits HTTPS traffic on TCP port 443.

A trusted TLS certificate/domain has not yet been configured. The current evaluation deployment therefore uses its public HTTP URL.

## Production Email

The Celery reminder infrastructure is active in production and its queued task execution has been verified.

Django currently uses the console email backend, which generates reminder messages in the Celery Worker logs rather than delivering them externally.

Mailjet SMTP integration remains under review.

External email delivery is therefore an optional enhancement to the already functional internal asynchronous Ride notification system.

---

# Main Pages

Local and production routes include:

- `/` - Home
- `/accounts/register/` - Registration
- `/accounts/login/` - Login
- `/accounts/my-profile/` - Private My Profile and Ride Notifications
- `/riders/list/` - Riders
- `/rides/list/` - Rides
- `/rides/ride-review/list/` - Ride Reviews
- `/assistance/list/` - Road Assistance
- `/services/garage/list/` - Garages
- `/services/garage-review/list/` - Garage Reviews
- `/privacy-policy/` - Public Privacy Policy
- `/api/rides/` - Ride API
- `/api/garages/` - Garage API

---

# Security and Ownership

The application uses several authorization and data-protection layers:

1. Authentication verifies that the user is logged in.
2. Group permissions determine whether the user may perform a category of operation.
3. View querysets restrict access to objects owned by the authenticated user.
4. Server-side ownership assignment prevents users from selecting another owner or reviewer through forms.
5. Existing Ride Reviews cannot be moved to another Ride during editing.
6. Existing Garage Reviews cannot be moved to another Garage during editing.
7. CSRF protection is enabled on POST operations.
8. Django ORM queries are used for database access.
9. Django template auto-escaping provides default protection when rendering template values.
10. Database constraints enforce uniqueness rules such as one Ride Review per Rider/Ride and one Garage Review per user/Garage.
11. The Ride Notification relationship prevents duplicate internal reminder objects for the same Ride.
12. Ride Notifications are retrieved through the currently authenticated user's reverse relationship.
13. My Profile is protected by `LoginRequiredMixin`.
14. Sensitive database credentials and the Django secret key are read from environment variables.
15. `DEBUG` and `ALLOWED_HOSTS` are environment-configurable.
16. Production runs with `DEBUG=False`.
17. Redis is bound to localhost rather than exposed publicly.
18. PostgreSQL is used locally on the production server rather than being exposed as a public application endpoint.
19. A publicly accessible Privacy Policy explains how the application collects and uses personal information.
20. Rider profile uploads are limited to 5 MB at model-validation level.

---

# Current Development Status

## Implemented

- Custom authentication
- Registration, login, and logout
- Django password validation
- User Groups and permissions
- Rider profiles
- 5 MB Rider profile-photo validation
- 7–15 digit phone validation for Riders and Garages
- Rides and participation
- Ride Reviews
- Dynamic Completed-Ride average overall rating
- Road Assistance
- Service catalogue
- Garages
- Garage Reviews
- Garage average ratings
- Custom star-rating filter
- PostgreSQL configuration
- Environment-variable configuration
- Environment-configurable `DEBUG`
- Environment-configurable `ALLOWED_HOSTS`
- `.env.example`
- `STATIC_ROOT` configuration
- My Profile account dashboard
- Internal Ride Notifications in My Profile
- Django REST Framework integration
- Public read-only Ride API
- Garage CRUD API with authentication and owner restrictions
- Celery asynchronous task processing
- Redis message broker integration
- Celery Beat hourly scheduling
- Automated reminder task for Planned Rides whose departure date is already in the past
- Celery-generated and updated internal Ride Notifications
- Organizer-specific notification access
- Notifications hidden before Celery processing
- Notifications displayed after Celery processing
- Notifications automatically hidden when the Ride is corrected
- Duplicate internal Notification prevention
- Duplicate email-reminder prevention
- Reminder reset when Ride departure date changes
- Successful production Redis/Celery/Notification verification
- Production reminder email generation through the console backend
- Custom 400, 403, 404, and 500 error pages
- Consistently styled delete confirmation pages
- Improved My Profile section separation
- Public Privacy Policy page
- Privacy Policy navigation through the shared footer
- Privacy Policy deployed on AWS
- Gunicorn production WSGI server
- Nginx reverse proxy
- Production static serving
- Production media serving
- Amazon Lightsail cloud deployment
- Static production IPv4 address
- Persistent production PostgreSQL database on the Lightsail instance
- Persistent Redis/Celery services
- Automatic production-service startup after server reboot
- GitHub-to-production update workflow
- Production API verification

## Remaining Before Final Submission

- Automated test suite with the required minimum of 20 tests
- Complete Mailjet compliance review if external SMTP delivery is still desired
- Configure Django SMTP using environment variables if Mailjet approves the account
- Verify real external email delivery if SMTP is enabled
- Final clean-install verification
- Final code-quality cleanup
- Final end-to-end requirements audit

Optional deployment enhancements:

- Custom domain
- Trusted HTTPS/TLS certificate
- External SMTP email delivery

---

# Author

Dragomir Zhelev