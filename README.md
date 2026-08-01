# Hardik_project_repo
  A desktop-based **Complaint Management System** developed using Python, Tkinter and MySQL, following the MVC (Model-View-Controller) architecture.

## Features

### Authentication

- Secure Login

- Customer Registration

- Role-Based Access Control

- SHA-256 Password Hashing

### Admin

- Manage Employees

- Manage Complaint Categories

- View All Complaints

- Assign Complaints to Employees

- Dashboard & Reports

### Employee

- View Assigned Complaints

- Update Complaint Status

- Add Remarks

- View Complaint History

### Customer

- Register Complaints

- Upload Supporting Images

- Track Complaint Status

- View Complaint History

- Submit Feedback

### Complaint Management

- Complaint Categories

- Priority Levels

- Complaint History

- Image Upload Support

- Status Tracking

### Reports

- Total Users

- Total Complaints

- Pending Complaints

- Resolved Complaints

- Feedback Statistics

---

# Tech Stack

- Python 3.x

- Tkinter

- MySQL

- mysql-connector-python

---

# Project Structure

```

Complaint-Management-System/

│

├── assets/

│

├── config/

│   ├── constants.py

│   ├── db_config.py

│   └── settings.py

│

├── controllers/

│

├── dao/

│

├── database/

│   ├── connection.py

│   ├── create_tables.py

│   └── insert_default_data.py

│

├── models/

│

├── utils/

│

├── views/

│

├── main.py

│

└── README.md

```

---

# Requirements

- Python 3.10+

- MySQL Server

- mysql-connector-python

Install dependency:

```bash

pip install mysql-connector-python

```

---

# Database Configuration

Edit **config/db_config.py** and update your MySQL credentials.

```python

HOST = "localhost"

USER = "root"

PASSWORD = "your_password"

DATABASE = "complaint_management"

PORT = 3306

```

---

# First Time Setup

Create the database and tables:

```bash

python -m database.create_tables

```

Insert default data:

```bash

python -m database.insert_default_data

```

---

# Default Admin Login

```

Email    : admin@gmail.com

Password : admin123

```

> Change the password after your first login.

---

# Run the Project

```bash

python main.py

```

---

# Database Tables

- users

- categories

- complaints

- complaint_history

- feedback

---

# Complaint Workflow

```

Customer

    │

    ▼

Register Complaint

    │

    ▼

Submitted

    │

    ▼

Under Review

    │

    ▼

Assigned

    │

    ▼

In Progress

    │

    ▼

Resolved

    │

    ▼

Closed

```

---

# Security

- SHA-256 Password Hashing

- Parameterized SQL Queries

- Regex Validation

- Role-Based Authorization

---

# Future Enhancements

- Email Notifications

- SMS Alerts

- PDF Report Export

- Advanced Search & Filters

- Graphical Dashboard
