# 🧑‍💼 Employee Management System (EMS)

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkgreen)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A **professional desktop-based Employee Management System** built using **Python, CustomTkinter, and MySQL**.  
Designed with a **modern dark UI** and structured architecture, this project demonstrates **real-world CRUD operations**, database integration, and clean GUI design.

> 🎓 Mini Project – B.Tech CSE (AI & ML) | 3rd Semester  
> 💼 Admin-dashboard inspired design

---

## ✨ Key Highlights

✔ Real-world database-backed application  
✔ Clean, modular Python architecture  
✔ Enterprise-style dark UI  
✔ MySQL persistence layer  
✔ Input validation & error handling  
✔ GitHub + Resume ready project  

---

## 🚀 Features

### 🔐 Authentication
- Secure admin login
- Credential validation

### 👨‍💼 Employee Management
- Add new employee records
- Update existing employee details
- Delete single or all employees
- View all employees in tabular format

### 🔍 Search & Filter
- Search by ID
- Search by Name
- Search by Phone
- Search by Role
- Search by Gender
- Search by Salary

### 🗄️ Database
- MySQL backend
- Automatic database & table creation
- Persistent storage

### 🎨 UI/UX
- Dark professional theme
- Rounded card layout
- Hover animations on buttons
- Clean typography (Segoe UI)
- Admin dashboard style

---

## 🧠 Tech Stack

| Layer | Technology |
|------|-----------|
| Language | Python |
| UI Framework | CustomTkinter |
| Database | MySQL |
| DB Connector | PyMySQL |
| Image Handling | Pillow (PIL) |
| Widgets | Tkinter (TreeView) |

---

## 🏗️ System Architecture
The application follows a layered architecture that separates responsibilities across different components, improving maintainability, readability, and scalability.

UI Layer (CustomTkinter)
        ↓
Application Logic (ems.py)
        ↓
Database Layer (database.py)
        ↓
MySQL Database

### Layer Responsibilities

- **UI Layer (CustomTkinter):**  
  Handles user interaction, input forms, buttons, and data presentation using a modern dark-themed interface.

- **Application Logic (ems.py):**  
  Contains core business logic, input validation, event handling, and coordination between the UI and database layers.

- **Database Layer (database.py):**  
  Manages database connectivity, SQL queries, CRUD operations, and ensures persistent data storage.

- **MySQL Database:**  
  Stores employee records permanently and supports structured querying for efficient data retrieval.
