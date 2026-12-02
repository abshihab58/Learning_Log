
<div align="center">

# 📚 Learning Log

### A Personal Learning Journal Built with Django

A web application to record, organize, and track learning topics and notes.

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-Web_Framework-green?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-Completed-brightgreen)]()

</div>

---

## 📖 About the Project

**Learning Log** is a Django-based web application that helps users keep track of what they are learning.

Users can create topics for different subjects and add entries to record their learning progress. It provides a simple way to organize learning notes and revisit previously learned topics.

This project is based on **Project 3: Web Applications** from *Python Crash Course* by Eric Matthes.

## ✨ Features

- User registration and authentication
- Create and manage learning topics
- Add learning entries to topics
- View topics and their entries
- Edit existing learning entries
- Organize learning notes in one place

## 🖥️ Screenshots

<div align="center">

### Home Page

<img src="images/home.jpeg" alt="Learning Log Home Page" width="85%">

### Learning Topics

<img src="images/topics.jpeg" alt="Learning Log Topics Page" width="85%">

</div>

## 🛠️ Built With

| Technology | Purpose |
|-----------|---------|
| Python | Backend programming |
| Django | Web application framework |
| HTML | Page structure |
| CSS | Styling |
| SQLite | Database |

## 🚀 Getting Started

Follow these instructions to run the project on your local machine.

### Prerequisites

- Python installed
- Git installed

### 1. Clone the Repository

```bash
git clone https://github.com/abshihab58/Learning_Log.git
```

### 2. Navigate to the Project Directory

```bash
cd Learning_Log
```

### 3. Create a Virtual Environment

```bash
python -m venv ll_env
```

### 4. Activate the Virtual Environment

For Windows:

```bash
ll_env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 📁 Project Structure

```text
Learning_Log/
│
├── accounts/
├── learning_logs/
├── ll_project/
├── images/
│   ├── home.jpeg
│   └── topics.jpeg
│
├── manage.py
├── requirements.txt
├── requirements_remote.txt
├── .gitignore
└── README.md
```

## 🎯 Learning Objectives

Through this project, I practiced:

- Building web applications with Django
- Working with Django models and databases
- Understanding views and URL mapping
- Creating and using Django templates
- Implementing user authentication
- Managing database migrations
- Using Git and GitHub for version control

## 👨‍💻 Author

**Abu Bakar Shihab**

[![GitHub](https://img.shields.io/badge/GitHub-abshihab58-black?logo=github)](https://github.com/abshihab58)

## 🙏 Acknowledgment

This project is inspired by *Python Crash Course* by Eric Matthes.

