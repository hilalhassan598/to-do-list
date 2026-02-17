# 📝 CLI To-Do List Application (Python + MySQL)

A simple Command Line Interface (CLI) based To-Do List application built
using **Python** and **MySQL**.\
This project allows users to manage tasks with priorities and status
updates directly from the terminal.

------------------------------------------------------------------------

## 🚀 Features

-   ➕ Add new tasks with priority (High / Medium / Low)
-   🔄 Update task status (Completed / Pending)
-   📋 View all tasks sorted by priority
-   ❌ Delete tasks (Only if completed)
-   📊 Clean tabular display using `PrettyTable`
-   🔐 Database validation before update/delete operations

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   Python 3
-   MySQL
-   PyMySQL
-   PrettyTable

------------------------------------------------------------------------

## 📂 Project Structure

    todo_app.py
    README.md

------------------------------------------------------------------------

## 🗄️ Database Setup

### 1️⃣ Create Database

``` sql
CREATE DATABASE testdb;
USE testdb;
```

### 2️⃣ Create Table

``` sql
CREATE TABLE tasks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    task VARCHAR(255) NOT NULL,
    priority ENUM('high','medium','low') NOT NULL,
    status ENUM('pending','completed') DEFAULT 'pending'
);
```

------------------------------------------------------------------------

## ⚙️ Installation & Setup

### 1️⃣ Install Required Packages

``` bash
pip install pymysql prettytable
```

### 2️⃣ Update Database Credentials (if needed)

Modify inside the `connection()` function:

``` python
return pymysql.connect(
    host='localhost',
    user='root',
    password='123456',
    database='testdb'
)
```

------------------------------------------------------------------------

## ▶️ How to Run

``` bash
python todo_app.py
```

You will see:

    --TO DO tasks--
    1.Add Task
    2.Update Task Status
    3.Show Task
    4.Delete Task
    5.Exit

------------------------------------------------------------------------

## 📌 Functional Overview

### 🔹 Add Task

-   Enter task name
-   Select priority (High / Medium / Low)
-   Default status is set to **Pending**

### 🔹 Update Task Status

-   View all tasks
-   Select task ID
-   Change status to Completed or Pending

### 🔹 Show Task

-   Displays all tasks sorted by priority:
    -   High
    -   Medium
    -   Low

### 🔹 Delete Task

-   Only completed tasks can be deleted
-   Prevents deletion of pending tasks

------------------------------------------------------------------------

## 🧠 Key Concepts Used

-   MySQL database connectivity using `pymysql`
-   Parameterized SQL queries
-   CLI input handling
-   Table formatting using `PrettyTable`
-   Validation checks before update/delete operations
-   Custom sorting using MySQL `FIELD()` function

------------------------------------------------------------------------

## 📈 Learning Outcomes

-   Database CRUD operations
-   CLI application structure
-   Clean database connection handling
-   Input validation and data integrity

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Add due dates for tasks
-   Add search functionality
-   Add filtering (completed/pending)
-   Convert into GUI version (Tkinter or Web App)
-   Add user authentication

------------------------------------------------------------------------

## 👨‍💻 Author

Hilal Hassan\
Python Developer \| Backend Enthusiast
