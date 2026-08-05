# 🏢 Visitor Management System Using Django

A modern **Visitor Management System (VMS)** built using **Python** and **Django** to streamline visitor registration, approval, tracking, and reporting. This project replaces traditional paper-based visitor registers with a secure, digital, and user-friendly web application.

---

## 📖 Table of Contents

- Introduction
- Features
- Technology Stack
- System Modules
- Screenshots
- Project Structure
- Installation Guide
- Configuration
- Database
- Usage
- User Roles
- Project Workflow
- Future Enhancements
- Contributing
- License
- Author

---

# 📌 Introduction

The Visitor Management System is a web-based application that helps organizations digitally manage visitors entering and leaving their premises.

Instead of using manual paper registers, this system provides:

- Digital visitor registration
- Employee approval system
- QR code visitor pass
- Check-In / Check-Out
- Dashboard Analytics
- Visitor Reports
- Email Notifications

The application is developed using Django following the **MVT (Model-View-Template)** architecture.

---

# ✨ Features

## Visitor Module

- Visitor Registration
- Upload Visitor Photo
- Aadhaar Validation
- PAN Validation
- View Visitor Details
- Update Visitor Details
- Delete Visitor
- Search Visitor
- Print Visitor Pass
- QR Code Generation
- Visitor Report

---

## Employee Module

- Employee Login
- Dashboard
- View Assigned Visitors
- Approve Visitor
- Reject Visitor
- Email Notification

---

## Admin Module

- Admin Login
- Dashboard Analytics
- Manage Visitors
- Manage Employees
- Generate Reports
- Check-In Management
- Check-Out Management
- Visitor Statistics

---

## Security Features

- Django Authentication
- CSRF Protection
- Login Required Views
- Form Validation
- Role Based Access
- Secure Database Storage

---

# 🚀 Technology Stack

## Backend

- Python 3.12
- Django 6.x

## Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

## Database

- SQLite

## Libraries

- Pillow
- qrcode
- django
- Bootstrap Icons

---

# 📂 Project Structure

```
Visitor-Management-System-Django/
│
├── visitor_management/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── visitors/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

# ⚙ Installation Guide

## Clone Repository

```bash
git clone https://github.com/anishdev875-ux/Visitor-Management-System-Django.git

cd Visitor-Management-System-Django
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv env

env\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv env

source env/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

or

```bash
pip install django pillow qrcode
```

---

## Database Migration

```bash
python manage.py makemigrations

python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

# 🗄 Database

Current Database

- SQLite

Can be upgraded to

- PostgreSQL
- MySQL

---

# 👤 User Roles

## Visitor

- Register
- Update Details
- View Visitor Pass

---

## Employee

- Login
- Approve Visitor
- Reject Visitor
- Check Visitor Status

---

## Administrator

- Full Dashboard
- Visitor Analytics
- Reports
- CRUD Operations
- User Management

---

# 🔄 Project Workflow

```
Visitor Registration
        │
        ▼
Store in Database
        │
        ▼
Employee Approval
      │      │
 Approved  Rejected
      │
      ▼
Generate QR Pass
      │
      ▼
Check-In
      │
      ▼
Check-Out
      │
      ▼
Reports & Analytics
```

---

# 📊 Major Functionalities

- Visitor Registration
- Employee Login
- Admin Dashboard
- Search Visitors
- QR Code
- Visitor Pass
- Visitor Report
- Email Notification
- Check-In
- Check-Out
- Analytics Dashboard
- Status Tracking

---

# 📸 Screenshots

Add screenshots inside

```
screenshots/
```

Example

```
screenshots/
│
├── home.png
├── register.png
├── dashboard.png
├── visitor_list.png
├── visitor_pass.png
├── reports.png
```

Then include:

```markdown
## Home

![Home](screenshots/home.png)

## Dashboard

![Dashboard](screenshots/dashboard.png)

## Visitor Registration

![Register](screenshots/register.png)
```

---

# 📈 Future Enhancements

- Facial Recognition
- RFID Integration
- Biometric Attendance
- SMS Notification
- WhatsApp Notification
- Mobile Application
- PostgreSQL Support
- AWS Deployment
- Docker Support
- Multi-Branch Management
- Visitor Appointment Booking
- AI Visitor Analytics

---

# 🤝 Contributing

1. Fork the repository

2. Create a branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Create Pull Request

---

# 📝 License

This project is developed for **educational and internship purposes**.

---

# 👨‍💻 Author

**Anish Dev**

B.Tech Computer Science & Engineering

Siksha 'O' Anusandhan University (ITER)

GitHub

https://github.com/anishdev875-ux

---

# ⭐ Support

If you like this project,

⭐ Star the repository

🍴 Fork it

📢 Share it

Thank You ❤️
