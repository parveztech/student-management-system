# student-management-system
A Student Management System built using Python, FastAPI, SQLite, and Jinja2.
# 🎓 Student Management System

## 📌 Project Overview

The **Student Management System** is a web-based application developed using Python FastAPI and SQLite. It helps users efficiently manage student information through a simple and user-friendly interface.

The application supports CRUD operations (Create, Read, Update, Delete), allowing users to add, view, update, and delete student records.

## 🚀 Features

- ➕ Add new student details.
- 📋 View all registered students.
- 🔍 View individual student information.
- ✏️ Update existing student records.
- 🗑️ Delete student records.
- 🗄️ Store and manage student information using SQLite.
- 🖥️ Display dynamic student data using Jinja2 templates.
- 🎨 User-friendly interface using HTML and CSS.

## 🛠️ Technologies Used

| **Technology** | **Description** |
|---|---|
| Python | Backend programming language |
| FastAPI | Backend web framework |
| SQLite | Database management |
| Jinja2 | Dynamic template rendering |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Client-side scripting |
| MySQL | Relational database technology |

## 📂 Project Structure

```text
Student-Management-System/
│
├── main.py
├── database.py
│
├── templates/
│   ├── home.html
│   ├── add_student.html
│   ├── single_std.html
│   └── update.html
│
├── static/
│   └── style.css
│
└── README.md
```

*Note: Update filenames if your actual project structure is different.*

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/parveztech/student-management-system.git
```

### Step 2: Navigate to Project Directory

```bash
cd student-management-system
```

### Step 3: Install Required Packages

```bash
pip install fastapi uvicorn jinja2 python-multipart
```

### Step 4: Run the Application

```bash
uvicorn main:app --reload
```

### Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:8000
```

## 🔄 CRUD Operations

The application implements all four CRUD operations to manage student records.

| **Operation** | **Description** |
|---|---|
| Create | Add new student details to the database |
| Read | Display all students and individual student details |
| Update | Modify existing student information |
| Delete | Remove student records from the database |

## 📚 Concepts Implemented

- Python Fundamentals and Functions
- FastAPI Routing
- HTTP Methods (GET and POST)
- CRUD Operations
- SQLite Database Connectivity
- SQL Queries
- HTML Forms and Form Handling
- Jinja2 Template Rendering
- Frontend and Backend Integration
- Database Management

## 🎯 Project Objective

The main objective of this project is to simplify student record management and gain practical experience in Python backend development, database connectivity, web application development, and CRUD operations.

## 👨‍💻 Author

** Mohd Parvez Musharraf**

Python Full Stack Developer | Backend Development Enthusiast

- **GitHub:** [parveztech](https://github.com/parveztech)
- **LinkedIn:** [Parvez Musharraf](https://www.linkedin.com/in/mohd-parvez-musharraf/)

---

⭐ If you find this project useful, feel free to explore the repository!

🚀 **Code. Learn. Build. Repeat.**
