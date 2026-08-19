# Internship Tracker

A full-stack web application for managing, tracking, and analyzing internship applications in one place.

The application supports user authentication and multi-user data isolation, allowing each user to securely manage their own internship applications.

## 🚀 Live Demo

**Live Application:** [Add your PythonAnywhere URL here]

## 📌 Overview

Applying to multiple internships can make it difficult to keep track of companies, roles, application dates, job links, and application progress.

Internship Tracker provides a centralized dashboard where users can manage their internship applications and monitor their progress.

The application includes authentication, application management, search and filtering, and basic analytics.

## ✨ Features

### 🔐 Authentication

- User registration
- Secure password hashing using Werkzeug
- User login and logout
- Session-based authentication
- Protected application routes

### 📋 Application Management

- Add internship applications
- Edit existing applications
- Delete applications
- Store company and role information
- Record application dates
- Store job posting links
- Track application status

### 🔎 Search & Filtering

- Search applications by company
- Search applications by role
- Filter applications by status

### 📊 Dashboard & Analytics

The dashboard provides an overview of:

- Total applications
- Applied applications
- Interview opportunities
- Selected applications
- Rejected applications
- Interview rate
- Selection rate
- Recent applications

### 👥 Multi-User Data Isolation

Each internship application is associated with the authenticated user's ID.

Database queries use the logged-in user's session to ensure users can only view and modify their own applications.

For example:

```sql
SELECT * FROM internships
WHERE user_id = ?

## 📸 Screenshots

### 🔐 Login
![Login](screenshots/login.png)

### 📊 Dashboard & Analytics
![Dashboard](screenshots/dashboard.png)

### 📋 Applications
![Applications](screenshots/applications.png)

### ➕ Add Internship
![Add Internship](screenshots/add-internship.png)
