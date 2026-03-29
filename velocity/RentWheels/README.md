# 🚗 Velocity — Car Rental Management System

A full-stack web application for renting cars online, built with **Flask** (Python) and **MySQL**. Velocity allows users to browse available cars, book rentals, make payments, and download invoices — while administrators can manage cars, users, bookings, and view revenue reports from a dedicated admin panel.

---

## 📑 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Database Schema](#-database-schema)
- [Application Routes](#-application-routes)
- [Database Views & Triggers](#-database-views--triggers)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Deployment](#-deployment)
- [Screenshots](#-screenshots)
- [License](#-license)

---

## ✨ Features

### 👤 User Features
- **User Registration & Login** — Secure authentication with hashed passwords (Werkzeug)
- **Browse Car Listings** — View all available cars with images, brand, model, year, and daily price
- **Car Details** — Detailed view of individual car specifications
- **Book a Car** — Select rental dates and book a car with automatic price calculation
- **Payment Processing** — Payment summary with 18% GST tax calculation
- **Download Invoice** — Generate and download PDF invoices for completed bookings
- **My Bookings** — View all personal bookings and their statuses

### 🔧 Admin Features
- **Admin Dashboard** — Central panel for all administrative operations
- **Manage Cars** — Add, edit, and delete cars (with image upload support)
- **Manage Users** — View and delete users (admin users are protected)
- **View Bookings** — View all bookings with ability to update statuses (Confirm/Cancel)
- **View Messages** — Read contact form submissions from users
- **Booking Summary** — Aggregated view of all bookings with payment info (DB View)
- **Revenue Report** — Daily revenue breakdown with tax details (DB View)
- **Car Availability** — View each car's total and active booking counts (DB View)

### 📌 General
- **About Us** page
- **FAQ** page
- **Contact Us** form — Messages are saved to the database
- **Session Management** — Secure login/logout with role-based access control
- **File Upload Validation** — Only JPG, PNG, GIF allowed; max 5MB

---

## 🛠 Tech Stack

| Layer         | Technology                              |
|---------------|-----------------------------------------|
| **Backend**   | Python 3.10, Flask 2.3.2               |
| **Database**  | MySQL 8.0 (via `mysql-connector-python`)|
| **Frontend**  | HTML5, CSS3, JavaScript                 |
| **Templating**| Jinja2 (Flask templates)                |
| **PDF Gen**   | fpdf2 2.8.5                             |
| **Auth**      | Werkzeug (password hashing)             |
| **Server**    | Gunicorn 21.2.0 (production)            |
| **Deployment**| Render                                  |

---

## 📁 Project Structure

```
Velocity/
│
├── app.py                    # Main Flask application (all routes & logic)
├── app_routes.py             # Blueprint with alternate route definitions
├── models.py                 # Database model functions (bookings, cars, etc.)
├── db_connection.py          # Standalone DB connection utility
├── setup_db.py               # Database setup script (creates DB & tables)
├── create_triggers.py        # Script to create MySQL triggers
├── test_db.py                # Database connection test script
│
├── velocity_db.sql           # SQL Server schema (original)
├── velocity_db_mysql.sql     # MySQL schema (migration-ready)
├── create_views.sql          # SQL views for analytics (BookingSummary, RevenueReport, CarAvailability)
│
├── templates/                # Jinja2 HTML templates
│   ├── base.html             #   └── Base layout template
│   ├── index.html            #   └── Home page
│   ├── about.html            #   └── About Us page
│   ├── faq.html              #   └── FAQ page
│   ├── contact.html          #   └── Contact Us form
│   ├── login.html            #   └── User login
│   ├── register.html         #   └── User registration
│   ├── car_listings.html     #   └── Browse all cars
│   ├── car_details.html      #   └── Individual car details
│   ├── book_car.html         #   └── Car booking form
│   ├── my_bookings.html      #   └── User's booking history
│   ├── payment_summary.html  #   └── Payment breakdown before confirmation
│   ├── payment_success.html  #   └── Payment confirmation page
│   ├── admin.html            #   └── Admin dashboard
│   ├── manage_cars.html      #   └── Admin: car management
│   ├── add_car.html          #   └── Admin: add new car form
│   ├── edit_car.html         #   └── Admin: edit car form
│   ├── manage_users.html     #   └── Admin: user management
│   ├── view_bookings.html    #   └── Admin: all bookings with status control
│   ├── view_messages.html    #   └── Admin: contact form messages
│   ├── booking_summary.html  #   └── Admin: booking summary view
│   ├── revenue_report.html   #   └── Admin: revenue analytics
│   └── car_availability.html #   └── Admin: car availability report
│
├── static/
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   ├── js/
│   │   └── script.js         # Client-side JavaScript
│   ├── images/
│   │   ├── black_bg.jpg      # Background image
│   │   └── cars/             # Uploaded car images
│   └── invoices/             # Generated PDF invoices
│
├── requirements.txt          # Python dependencies
├── runtime.txt               # Python version specification (3.10.12)
├── Procfile                  # Gunicorn process file (Heroku/Render)
├── render.yaml               # Render deployment configuration
└── README.md                 # Project documentation (this file)
```

---

## 🗄 Database Schema

The application uses **5 tables** in the `Velocity` MySQL database:

```mermaid
erDiagram
    Users ||--o{ Bookings : places
    Cars ||--o{ Bookings : "is booked in"
    Bookings ||--o| Payments : "has payment"
    ContactUs }o--|| Users : "submitted by"

    Users {
        INT user_id PK
        VARCHAR full_name
        VARCHAR email UK
        VARCHAR phone
        VARCHAR password_hash
        TINYINT is_admin
        DATETIME created_at
    }

    Cars {
        INT car_id PK
        VARCHAR car_name
        VARCHAR brand
        VARCHAR model
        INT year
        DECIMAL price_per_day
        VARCHAR image_url
        TINYINT is_available
        DATETIME created_at
    }

    Bookings {
        INT booking_id PK
        INT user_id FK
        INT car_id FK
        DATE start_date
        DATE end_date
        DECIMAL total_price
        VARCHAR status
        DATETIME created_at
    }

    Payments {
        INT payment_id PK
        INT booking_id FK
        DECIMAL amount
        DECIMAL tax
        DECIMAL total_amount
        VARCHAR payment_status
        DATETIME created_at
    }

    ContactUs {
        INT message_id PK
        VARCHAR name
        VARCHAR email
        VARCHAR message
        DATETIME created_at
    }
```

---

## 🌐 Application Routes

### Public Routes

| Method       | Endpoint                    | Description                    |
|--------------|-----------------------------|--------------------------------|
| `GET`        | `/`                         | Home page                      |
| `GET`        | `/about`                    | About Us page                  |
| `GET`        | `/faq`                      | FAQ page                       |
| `GET/POST`   | `/contact`                  | Contact form                   |
| `GET`        | `/car_listings`             | Browse all cars                |
| `GET`        | `/car_details/<car_id>`     | View car details               |
| `GET/POST`   | `/login`                    | User login                     |
| `GET/POST`   | `/register`                 | User registration              |
| `GET`        | `/logout`                   | Logout and clear session       |

### Authenticated User Routes

| Method       | Endpoint                           | Description                      |
|--------------|------------------------------------|----------------------------------|
| `GET/POST`   | `/book_car/<car_id>`               | Book a car                       |
| `GET`        | `/payment_summary/<booking_id>`    | View payment breakdown           |
| `POST`       | `/confirm_payment/<booking_id>`    | Confirm and process payment      |
| `GET`        | `/payment_success/<booking_id>`    | Payment confirmation page        |
| `GET`        | `/download_invoice/<booking_id>`   | Download PDF invoice             |
| `GET`        | `/my_bookings`                     | View personal booking history    |

### Admin Routes (requires `is_admin = 1`)

| Method       | Endpoint                         | Description                       |
|--------------|----------------------------------|-----------------------------------|
| `GET`        | `/admin`                         | Admin dashboard                   |
| `GET`        | `/admin/manage-cars`             | List all cars                     |
| `GET/POST`   | `/admin/add-car`                 | Add a new car                     |
| `GET/POST`   | `/admin/edit-car/<car_id>`       | Edit an existing car              |
| `GET`        | `/admin/delete-car/<car_id>`     | Delete a car                      |
| `GET`        | `/admin/manage-users`            | List all users                    |
| `GET`        | `/admin/delete-user/<user_id>`   | Delete a user                     |
| `GET/POST`   | `/admin/view-bookings`           | View & update booking statuses    |
| `GET`        | `/admin/view-messages`           | View contact form messages        |
| `GET`        | `/admin/booking-summary`         | Booking summary analytics         |
| `GET`        | `/admin/revenue-report`          | Revenue report analytics          |
| `GET`        | `/admin/car-availability`        | Car availability report           |

---

## 📊 Database Views & Triggers

### Views (`create_views.sql`)

| View Name          | Purpose                                                              |
|--------------------|----------------------------------------------------------------------|
| `BookingSummary`   | Joins Bookings, Users, Cars, and Payments for a complete overview    |
| `RevenueReport`    | Daily revenue aggregation with tax and net revenue breakdown         |
| `CarAvailability`  | Per-car booking counts and active booking counts                     |

### Triggers (`create_triggers.py`)

| Trigger Name                               | Event                    | Action                                        |
|--------------------------------------------|--------------------------|-----------------------------------------------|
| `update_booking_status_on_payment`         | `AFTER UPDATE` on Payments | Sets booking status to `Confirmed` when payment is `Completed` |
| `update_car_availability_on_booking`       | `AFTER UPDATE` on Bookings | Sets `is_available = 0` when booking is `Confirmed` |
| `restore_car_availability_on_cancellation` | `AFTER UPDATE` on Bookings | Sets `is_available = 1` when booking is `Cancelled` |

---

## 📋 Prerequisites

- **Python** 3.10+
- **MySQL** 8.0+ (running on port `3307`)
- **pip** (Python package manager)
- **Git** (optional, for version control)

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Velocity.git
cd Velocity
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Update the database connection settings in `app.py`, `models.py`, and `db_connection.py`:

```python
host = "localhost"
port = 3307
user = "root"
password = "your_password"
database = "Velocity"
```

### 5. Set Up the Database

```bash
# Option A: Run the setup script
python setup_db.py

# Option B: Manually import the SQL file
mysql -u root -p < velocity_db_mysql.sql
```

### 6. Create Views and Triggers

```bash
# Import views
mysql -u root -p Velocity < create_views.sql

# Create triggers
python create_triggers.py
```

### 7. Run the Application

```bash
# Development
python app.py

# Production
gunicorn app:app
```

The app will be available at **http://localhost:5000**

---

## ☁ Deployment

The project is configured for deployment on **Render**:

- **`Procfile`** — Defines the Gunicorn web process
- **`render.yaml`** — Auto-deploy configuration for Render
- **`runtime.txt`** — Specifies Python 3.10.12

To deploy:
1. Push the repository to GitHub
2. Connect the repo to [Render](https://render.com)
3. Render will automatically build and deploy using the provided configuration

---

## 📸 Screenshots

> _Add screenshots of the application here to showcase the UI._

---

## 📝 License

This project is developed for educational purposes.

---

> Built with ❤️ by Velocity using Flask & MySQL
