# Internship Tracker

A full-stack web application for managing, tracking, and analyzing internship applications in one place.

The application supports user authentication and multi-user data isolation, allowing each user to securely manage their own internship applications.

## 🚀 Live Demo

**Live Application:** https://paulprasannaj.pythonanywhere.com/

## 💡 Why I Built This

Managing multiple internship applications across different platforms can become difficult to track.

I built Internship Tracker to solve this problem by providing a centralized platform for managing applications, monitoring status, and analyzing progress.

The project also implements authentication and user-level data isolation to ensure that users can only access their own applications.

## 📌 Overview

Applying to multiple internships can make it difficult to keep track of companies, roles, application dates, job links, and application progress.

Internship Tracker provides a centralized dashboard where users can manage their internship applications and monitor their progress.

The application includes authentication, application management, search and filtering, and basic analytics.

## 🧠 Technical Highlights

- Implemented session-based authentication using Flask
- Passwords securely hashed using Werkzeug
- Designed SQLite database schema for users and internship applications
- Implemented user-level data isolation using `user_id`
- Protected CRUD operations using authenticated user IDs
- Implemented search and status-based filtering
- Built dashboard analytics using Python
- Deployed the application using PythonAnywhere
- Managed source code and version history using Git and GitHub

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

## 📸 Screenshots

### 🔐 Login
![Login](screenshots/login.png.png)

### 📊 Dashboard & Analytics
![Dashboard](screenshots/dashboard.png.png)

### 📋 Applications
![Applications](screenshots/applications.png.png)

### ➕ Add Internship
![Add Internship](screenshots/add-internships.png.png)
