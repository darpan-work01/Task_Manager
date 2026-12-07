# 📋 TaskFlow – Django Task Manager

🚀 **TaskFlow** is a web-based task management application built using Django. It helps users organize daily tasks, manage categories, track progress, and monitor productivity through an interactive dashboard and reports.

## ✨ Features

- 🔐 User registration, login and logout
- 📊 Dashboard with task statistics
- ➕ Create, view, update and delete tasks
- 📁 Category management
- 🎯 Task priorities: Low, Medium and High
- 🔄 Task statuses: Pending, In Progress and Completed
- 🔍 Task search and filters
- 📅 Calendar view
- 📈 Reports and progress statistics
- 👤 User profile management
- 🔑 Password change functionality
- 📱 Responsive user interface
- 🔒 User-specific task and category access

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Programming Language |
| 🎯 Django | Backend Framework |
| 🌐 HTML | Page Structure |
| 🎨 CSS | Styling |
| ⚡ JavaScript | Interactive Features |
| 🅱️ Bootstrap 5 | Responsive UI Framework |
| 🗄️ SQLite | Database |
| 🎨 Bootstrap Icons | Interface Icons |
| 🔐 python-dotenv | Environment Variables |

## 📌 Requirements

- Python 3.14.5
- Django 6.1.4
- pip

## ⚙️ Installation & Setup

Follow these steps to run TaskFlow locally.

**1. Clone the repository**

```bash
git clone https://github.com/darpan-work01/Task_Manager.git
```

**2. Open the project folder**

```bash
cd Task_Manager
```

**3. Create a virtual environment**

```bash
py -m venv venv
```

**4. Activate the virtual environment**

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Create your environment file**

```powershell
Copy-Item .env.example .env
```

**7. Generate a new Django secret key**

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Add the generated key to your local `.env` file.

**8. Apply database migrations**

```bash
python manage.py migrate
```

**9. Create an administrator account (Optional)**

```bash
python manage.py createsuperuser
```

**10. Start the development server**

```bash
python manage.py runserver
```

**11. Open the application**

Visit the following address in your browser:

http://127.0.0.1:8000/

## 🧪 Running Tests

Run automated tests using:

```bash
python manage.py test
```

## 🔒 Security

- Secret keys are stored in environment variables.
- The `.env` file is excluded from Git.
- Users can access only their own tasks and categories.
- Authentication is required for protected pages.

## 🗄️ Database

TaskFlow uses **SQLite** as its default database.

## 📂 Project Structure

```text
Task_Manager/
│
├── core/
├── tasks/
├── static/
│   ├── css/
│   └── js/
├── templates/
│   ├── registration/
│   └── tasks/
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 📌 Project Status

✅ TaskFlow is a Django-based task management project demonstrating:

- Django authentication
- Database models and relationships
- CRUD operations
- Task and category management
- Search and filtering
- Dashboard and reporting
- Automated testing

---

⭐ **TaskFlow – Organize Your Work, Track Your Progress, and Stay Productive!**