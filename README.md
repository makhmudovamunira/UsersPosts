# 📝 UsersBlogs

A Django-powered blogging platform where users can create posts, interact through comments, and publish content after administrator approval.

## 📖 About The Project

UsersBlogs is a web application developed with Django that allows registered users to create and share blog posts. To maintain content quality, newly created posts must be approved by an administrator before becoming visible to the public.

The project demonstrates authentication, authorization, content moderation, media management, and relational database design using Django.

## ✨ Features

### 👤 User Management

* User Registration
* Login
* Logout
* User Authentication

### 📰 Post Management

* Create New Posts
* Edit Own Posts
* Delete Own Posts
* Upload Post Images
* Assign Categories
* Add Tags
* View Detailed Post Information

### 💬 Comment System

* Users can leave comments on posts
* Comments are displayed on each post detail page
* Interactive discussion under posts

### ✅ Admin Moderation

* New posts require administrator approval
* Approved posts appear on the public website
* Unapproved posts remain hidden from regular users

## 📂 Post Structure

Each post contains:

* Title
* Content
* Image
* Category
* Tags
* Author Information
* Publication Date

## 🛠️ Technologies Used

* Python
* Django
* SQLite / PostgreSQL
* HTML5
* CSS3
* Bootstrap
* JavaScript

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/makhmudovamunira/UsersPosts.git
cd UsersPosts
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create an admin user:

```bash
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

Open in browser:

```text
http://127.0.0.1:8000/
```

## 📁 Project Structure

```text
UsersBlogs/
│
├── config/
├── posts/
├── users/
├── templates/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

## 🎯 Learning Objectives

This project was developed to practice:

* Django Models
* Class-Based Views
* User Authentication
* Form Handling
* File Uploads
* Database Relationships
* CRUD Operations
* Content Moderation Workflow

## 👩‍💻 Author

Munira Makhmudova

Backend Developer | Django Developer

GitHub:
https://github.com/makhmudovamunira

Email:
[makhmudovamuni007@gmail.com](mailto:makhmudovamuni007@gmail.com)
