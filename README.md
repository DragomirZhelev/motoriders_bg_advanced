# MotoRiders BG

MotoRiders BG is an advanced Django web application for motorcycle riders and motorcycle enthusiasts in Bulgaria.

The platform allows users to register accounts, create Rider profiles, organize and join motorcycle rides, publish Ride Reviews, request roadside assistance, discover motorcycle garages and their services, submit Garage Reviews and ratings, and access RESTful API services.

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
- Reviewer assigned automatically from the authenticated Rider
- Reviewer cannot be selected manually
- Search by Ride title or reviewer information
- Reviews restricted to:
  - The Ride organizer
  - Riders who participated in the Ride
- Reviews allowed only for Rides with **Completed** status
- One Rider can review a particular Ride only once
- Duplicate Reviews prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Ride Review is created, its associated Ride cannot be changed during editing
- Rating fields include:
  - Overall Ride experience
  - Road conditions
  - Scenery
  - Riding difficulty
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

- Registered Users can submit Garage Reviews
- Reviewer assigned automatically from the authenticated `AppUser`
- Reviewer cannot be selected manually
- A Garage owner cannot review their own Garage
- One user can submit only one Review for a particular Garage
- Duplicate Reviews prevented using a database `UniqueConstraint`
- Review authors can edit and delete only their own Reviews
- Once a Garage Review is created, the associated Garage cannot be changed during editing
- Other users can view Reviews but cannot modify them
- Ratings use a 1-to-5 scale
- Garage average rating calculated dynamically using Django ORM `Avg()`
- Average rating is not stored redundantly
- Average rating displayed numerically
- Custom template filter renders visual star ratings
- Bootstrap styling highlights the star rating

---

# My Profile

Authenticated users have access to a private **My Profile** page.

The page uses the currently authenticated `AppUser` and existing reverse model relationships.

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

A notification is displayed only when:

- The notification belongs to the currently authenticated `AppUser`
- The related Ride still has status **Planned**
- The related Ride's departure date is already in the past
- Celery has processed the reminder
- The Ride's `reminder_sent` field is `True`

This means that simply having an overdue Ride is not enough to display a message. The asynchronous Celery task must process the Ride first.

When a notification is displayed, the organizer can follow its **View Ride** link directly to the relevant Ride.

If the organizer:

- Changes the departure date into the future
- Changes the Ride status to Completed
- Changes the Ride status to Cancelled

the notification stops appearing in My Profile.

The underlying Notification may remain stored, allowing Celery to update and reuse it if the same Ride later becomes overdue again.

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
- Public REST API data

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

## Why the Privacy Policy Was Added

The Privacy Policy was introduced while attempting to configure external SMTP email delivery for the Celery Ride-reminder functionality using Mailjet.

The intended external email-reminder flow was:

**Celery Beat → Redis → Celery Worker → Django `send_mail()` → Mailjet SMTP → Registered User email**

During the Mailjet account and sender-verification process, a publicly accessible Privacy Policy was required to document how MotoRiders BG collects and uses registered users' email addresses.

For this reason, the Privacy Policy was implemented in the application, deployed publicly on AWS, and linked through the shared footer.

The external SMTP integration could not be completed for the final examination deployment because Mailjet required an authenticated custom sending domain with appropriate SPF/DKIM configuration. MotoRiders BG is a personal educational examination project deployed directly through an AWS Lightsail static public IP and does not use a custom domain.

As a result, external Mailjet SMTP delivery is not part of the final project deployment.

The Privacy Policy remains part of MotoRiders BG because it provides transparent information about the personal information collected by the application and how that information is used.

The absence of external SMTP delivery does not affect the implemented asynchronous Ride-reminder functionality. Celery, Redis, and Celery Beat continue to process reminders. The user-facing reminder is delivered through the internal My Profile Notification system, while Django's console email backend demonstrates the email-generation path without delivering messages externally.

## Implementation

The Privacy Policy uses:

- `PrivacyPolicyView` in `common/views.py`
- `templates/common/privacy-policy.html`
- URL registration in `common/urls.py`
- A navigation link in the shared footer

Because the footer is included through the application's base template, the Privacy Policy is accessible throughout the application and is not an orphan page.

The Privacy Policy is deployed on the AWS production version.

---

# Forms and Validation

The project implements validation at both form and model level.

Functionality includes:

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

The project uses Django's standard password validators:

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
- Owner-restricted querysets

Permissions determine whether an account may perform an operation, while ownership filtering determines which specific objects that account may modify.

---

# Data Migrations

The project uses custom Django data migrations for required initial application data.

These migrations create:

- Initial motorcycle Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Garage Review permissions

Regular schema migrations maintain the application's model structure, including:

- Rider profile-photo validation metadata
- Rider phone-number constraints
- Garage phone-number constraints
- Ride reminder state
- Ride Notification model
- Ride estimated-duration field configuration

This makes required application configuration and database structure reproducible across local, clean-install, evaluation, and production databases.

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

The API functionality is covered by automated tests and has also been verified on the AWS deployment.

---

# Asynchronous Processing

MotoRiders BG uses **Celery with Redis** for asynchronous background processing.

## Planned Ride Reminder Task

The application contains a Celery task that checks for Rides that:

- Still have status **Planned**
- Have a departure date and time in the past
- Have `reminder_sent=False`

When a matching Ride is found:

1. The Ride organizer is identified.
2. The organizer's authenticated `AppUser` is retrieved.
3. The organizer's email address and full name are retrieved.
4. A reminder message is generated.
5. The task checks whether the Ride already has an internal `Notification`.
6. If no Notification exists, a new Notification is created for the organizer.
7. If a Notification already exists, its message is updated.
8. Django's email functionality generates the corresponding email reminder.
9. The Ride's `reminder_sent` flag is set to `True`.

The asynchronous workflow produces:

- A fully functional internal notification visible in My Profile
- An email message generated through Django's configured email backend

## Reminder Reset

If the Ride organizer changes the departure date, `RideEditView` resets:

`reminder_sent=False`

This allows the same Ride to become eligible for future asynchronous processing.

An existing internal Notification is reused instead of being duplicated.

## Internal Notification Lifecycle

Example lifecycle:

1. Ride status is Planned.
2. Departure date passes.
3. `reminder_sent` remains False until Celery processes the Ride.
4. Before Celery processing, My Profile does not display a reminder.
5. Celery processes the Ride.
6. Notification is created or updated.
7. `reminder_sent=True`.
8. My Profile displays the reminder.
9. Organizer changes the Ride departure date into the future.
10. `RideEditView` resets `reminder_sent=False`.
11. My Profile stops displaying the reminder.
12. If the Ride later becomes overdue again, Celery can update and reactivate the existing Notification.

This lifecycle has also been manually verified by moving an overdue Ride's departure date into the future, confirming that its Notification disappeared, moving the departure date back into the past, processing the task again, and confirming that the existing Notification became visible again.

## Celery Beat

Celery Beat schedules the stale Planned-Ride check automatically every:

- 3600 seconds
- 60 minutes
- 1 hour

No web request is required to initiate the background processing.

---

# Email Reminder Implementation

The Celery Ride-reminder task integrates Django's `send_mail()` functionality.

In the final project configuration, **external SMTP delivery is not enabled**.

Django uses its console email backend for the reminder email path.

As a result:

- Celery executes the email-generation code asynchronously.
- The generated reminder email is written to the Celery Worker output/log.
- No external email is sent to the user's mailbox.
- The internal My Profile Notification provides the fully functional user-facing asynchronous reminder.

External SMTP delivery was investigated using Mailjet.

During the Mailjet configuration and compliance process, the application's sender address and public Privacy Policy were prepared as part of the attempted SMTP integration.

Mailjet's production setup required an authenticated custom sending domain with SPF/DKIM configuration. MotoRiders BG is an educational examination project deployed directly using an AWS Lightsail public IP and does not use a custom domain.

For that reason, external Mailjet SMTP delivery is not part of the final project configuration.

This does not affect the implemented asynchronous-processing functionality.

The functional asynchronous production path is:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

The email-generation path is:

**Celery Worker → Django `send_mail()` → Console Email Backend → Celery Worker logs**

No Mailjet or other external SMTP credentials are required to install or run the final project.

---

# Production Asynchronous Services

In production:

- Redis runs as a local Linux service
- Celery Worker runs as a `systemd` service
- Celery Beat runs as a separate `systemd` service
- Celery Worker and Beat are enabled to start automatically after instance reboot
- Redis listens locally rather than being publicly exposed

The production asynchronous path is:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

## Production Celery and Notification Verification

The background reminder task has been tested through the actual production Redis queue using Celery's `.delay()` method.

The production test confirmed:

- Production Ride was Planned
- Production Ride had a departure date in the past
- `reminder_sent=False`
- No internal Notification existed initially
- No Ride notification was visible in My Profile before Celery processing
- `.delay()` successfully queued the task through Redis
- Production Celery Worker processed the task
- Notification was created for the correct Ride organizer
- `reminder_sent` changed to `True`
- Refreshing My Profile displayed the internal Ride notification
- Notification linked back to the relevant Ride
- Changing the Ride's departure date into the future removed the notification from My Profile
- Gunicorn, Celery Worker, and Celery Beat remained active after deployment

This demonstrates an observable user-facing result generated by the application's asynchronous production infrastructure.

---

# Automated Tests

MotoRiders BG includes **26 automated Django tests**, exceeding the required minimum of 20 tests.

The test suite covers representative functionality across the project, including:

- Custom validators
- Form validation
- Model logic
- Authentication and user-related views
- User Group assignment
- Rider functionality
- Ride participation restrictions
- Road Assistance restrictions
- Garage Review business rules
- Celery reminder logic
- Ride REST API
- Garage REST API

Examples include tests for:

- Name validation
- Phone-number validation
- Rider profile-image validation
- Rider city selection rules
- Ride departure-date validation
- Ride average-rating calculation
- Registration and automatic Group assignment
- Authentication protection for My Profile
- Rider Group assignment
- Ride join restrictions
- Road Assistance ownership/status restrictions
- Garage owner being prevented from reviewing their own Garage
- Duplicate Garage Review prevention
- Asynchronous reminder-task behavior
- Ride API list/detail responses
- Garage API create/update behavior

Run the complete suite with:

`python manage.py test`

The final test suite contains **26 tests and passes successfully**.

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
- Responsive Bootstrap layout
- Dark motorcycle-themed interface

Custom error pages:

- 400 Bad Request
- 403 Permission Denied
- 404 Page Not Found
- 500 Internal Server Error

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

Exact Python dependency versions are available in `requirements.txt`.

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

Copy:

`.env.example`

to:

`.env`

Replace the example values with local environment values.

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

A typical local configuration uses:

`DEBUG=True`

`ALLOWED_HOSTS=127.0.0.1,localhost`

`CELERY_BROKER_URL=redis://localhost:6379/0`

The real `.env` file is excluded from version control and must not be committed.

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

The default local broker configuration is:

`redis://localhost:6379/0`

## Start Celery Worker

Start the Celery Worker from the project root with the virtual environment activated.

The Worker executes queued asynchronous tasks, including Ride reminder processing.

## Start Celery Beat

Run Celery Beat as a separate process.

Celery Beat schedules the Planned-Ride reminder task every hour.

## Start Django

`python manage.py runserver`

Open:

`http://127.0.0.1:8000/`

---

# Clean-Install Verification

The final GitHub repository has been verified using a completely separate fresh local installation.

The verification procedure was:

1. Clone the repository from GitHub into a new directory.
2. Create a new Python virtual environment.
3. Install dependencies exclusively from `requirements.txt`.
4. Create `.env` from the committed `.env.example`.
5. Create a new empty PostgreSQL database.
6. Apply all Django migrations.
7. Confirm that initial Service, Group, and permission data migrations execute successfully.
8. Run `python manage.py check`.
9. Confirm that Django reports no system-check issues.
10. Start the application with `python manage.py runserver`.
11. Load the application home page successfully through `http://127.0.0.1:8000/`.

This verifies that the repository can be downloaded, installed, migrated, and started without relying on the original development environment.

---

# Static and Media Files

## Static Files

Django uses:

`STATIC_URL = 'static/'`

and:

`STATIC_ROOT = BASE_DIR / 'staticfiles'`

`staticfiles/` contains generated deployment output and is excluded from version control.

In production, static files are collected using:

`python manage.py collectstatic --noinput`

Nginx serves the collected static files directly.

## Media Files

Uploaded Rider profile images are stored under the configured `MEDIA_ROOT`.

During local development Django serves media files while `DEBUG=True`.

In production, media files are stored on the Lightsail instance and served by Nginx.

Production media upload and display have been verified with a Rider profile photo.

Rider profile images are protected by the 5 MB model-level file-size validator.

---

# Environment Variables and Credentials

Sensitive and environment-specific values are loaded using `python-dotenv`.

The project supports environment-specific values for:

- `SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `CELERY_BROKER_URL`
- `DEBUG`
- `ALLOWED_HOSTS`

`.env.example` documents the expected variables and safe example values.

The real `.env` file is excluded through `.gitignore` and must not be committed.

Local and production installations can therefore use separate credentials, hosts, debug settings, databases, and Redis locations without source-code changes.

---

# Runtime Files

Celery Beat generates a runtime schedule file named:

`celerybeat-schedule`

This file is excluded from version control.

Generated `staticfiles/`, local `.env`, and local media uploads are also excluded where appropriate.

---

# Production Deployment

MotoRiders BG is deployed on **Amazon Web Services using Amazon Lightsail**.

## Production URL

`http://3.125.133.34`

A Lightsail static IPv4 address is attached to the instance so that the public address remains stable after server restarts.

## Production Server

- Ubuntu 24.04 LTS
- General Purpose Lightsail instance
- 2 GB RAM
- 2 vCPUs
- 60 GB SSD
- Frankfurt AWS Region
- Dual-stack networking
- Static public IPv4 address

## Production Architecture

Web requests:

**Browser → Nginx → Gunicorn → Django → PostgreSQL**

Asynchronous processing:

**Celery Beat → Redis → Celery Worker → Django/PostgreSQL → Notification → My Profile**

Email generation:

**Celery Worker → Django Email → Console Email Backend → Celery Worker logs**

The deployment keeps Django, Gunicorn, Nginx, PostgreSQL, Redis, Celery Worker, and Celery Beat on the same Lightsail instance.

## Production Services

The following Linux services are configured and enabled:

- `nginx`
- `gunicorn`
- `postgresql`
- `redis-server`
- `celery`
- `celerybeat`

Gunicorn runs Django using two worker processes and listens internally on:

`127.0.0.1:8000`

Nginx receives public HTTP traffic on port 80 and forwards application requests to Gunicorn.

Redis listens locally on:

`127.0.0.1:6379`

and is not publicly exposed.

## Automatic Recovery

All six production services have been verified after a complete Lightsail instance reboot.

After reboot:

- Nginx returned to active
- Gunicorn returned to active
- PostgreSQL returned to active
- Redis returned to active
- Celery Worker returned to active
- Celery Beat returned to active
- MotoRiders BG became publicly available without manually restarting application services

## Production Database

Production uses PostgreSQL running on the Lightsail server.

Database connection values are supplied through the production `.env` file rather than being hardcoded.

All Django schema and data migrations have been successfully applied to production, including:

- Application database structure
- Service catalogue
- Registered Users Group
- Riders Group
- Group permissions
- Garage Review permissions
- Ride reminder state
- Ride Notification model
- Rider image-size validation metadata
- Rider and Garage phone-number field updates
- Ride estimated-duration field update

## Production Functionality Verified

The deployed application has been manually verified for:

- Public home page
- Responsive application styling
- User registration
- User login
- Private My Profile
- Rider creation
- Rider profile-photo upload
- Media-file display
- Ride creation
- Ride list and detail display
- Garage creation and Service selection
- Road Assistance request creation
- Ride API
- Garage API
- Custom error handling
- PostgreSQL writes
- Redis availability
- Celery Worker startup
- Celery task registration
- Celery Beat scheduling
- Queued Celery execution through `.delay()`
- Internal Ride Notification creation
- Notification visibility after Celery processing
- Organizer-specific notification display
- Notification link to the relevant Ride
- Notification disappearance after moving departure into the future
- `reminder_sent` state transitions
- Automatic service recovery after server reboot

---

# Updating Production

Development changes are committed and pushed to the public GitHub repository.

The production server is synchronized with the GitHub `main` branch by running:

`git pull origin main`

If `requirements.txt` changed:

`python -m pip install -r requirements.txt`

If database migrations changed:

`python manage.py migrate`

If static assets changed:

`python manage.py collectstatic --noinput`

After application-code changes:

`sudo systemctl restart gunicorn celery celerybeat`

Nginx is reloaded when its configuration changes:

`sudo systemctl reload nginx`

This workflow has been verified during production updates.

---

# HTTPS

The Lightsail firewall permits HTTPS traffic on TCP port 443.

MotoRiders BG does not use a custom domain or trusted TLS certificate.

The final evaluation deployment therefore uses its public HTTP URL.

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

- Authentication verifies that the user is logged in
- Group permissions determine whether an account may perform a category of operation
- Owner-restricted querysets determine which individual objects may be modified
- Server-side ownership assignment prevents users from selecting arbitrary owners or reviewers
- Existing Ride Reviews cannot be moved to another Ride
- Existing Garage Reviews cannot be moved to another Garage
- CSRF protection is enabled for POST operations
- Django ORM is used for database access
- Django template auto-escaping provides default protection for rendered values
- Database constraints enforce Review uniqueness
- Ride Notification relationships prevent duplicate internal reminders for the same Ride
- Ride Notifications are accessed through the authenticated user
- My Profile is protected by `LoginRequiredMixin`
- Database credentials and Django secret key are read from environment variables
- `DEBUG` and `ALLOWED_HOSTS` are environment-configurable
- Production uses `DEBUG=False`
- Redis is bound to localhost
- PostgreSQL is not exposed as a public application endpoint
- Public Privacy Policy explains application data usage
- Rider profile uploads are limited to 5 MB at model-validation level

---

# Final Project Status

MotoRiders BG is fully implemented, tested, reproducibly installable, and deployed.

The final project includes:

- Custom authentication
- Registration, login, and logout
- User Groups and permissions
- Rider profiles
- Rider image and phone validation
- Rides and participation
- Ride Reviews
- Dynamic Completed-Ride average ratings
- Road Assistance
- Motorcycle Service catalogue
- Garages
- Garage Reviews and average ratings
- PostgreSQL
- Environment-variable configuration
- My Profile dashboard
- Internal asynchronous Ride Notifications
- Django 6.1.4
- Django REST Framework 3.18.3
- Public Ride API
- Authenticated owner-controlled Garage API
- Celery asynchronous processing
- Redis message broker
- Celery Beat hourly scheduling
- Planned-Ride reminder processing
- Console-generated asynchronous email reminders
- 26 automated tests
- Custom 400, 403, 404, and 500 error pages
- Public Privacy Policy
- Reproducible custom data migrations
- Successful fresh GitHub clean-install verification
- Gunicorn production WSGI server
- Nginx reverse proxy
- Production static/media serving
- AWS Lightsail deployment
- Static production IPv4
- Production PostgreSQL
- Persistent Redis/Celery services
- Automatic production-service recovery
- GitHub-to-production update workflow

External SMTP email delivery is intentionally not part of the final deployment because the investigated Mailjet SMTP configuration required a custom authenticated sending domain with SPF/DKIM configuration.

The Privacy Policy was originally introduced as part of that attempted Mailjet email integration and remains in the final application as a public explanation of how MotoRiders BG collects and uses personal information.

The asynchronous Ride-reminder functionality remains fully implemented through the internal Notification system. The email-generation path is additionally exercised using Django's console email backend.

---

# Author

Dragomir Zhelev