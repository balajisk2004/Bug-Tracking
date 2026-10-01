# 🐛 Bug Tracking System

A full-featured Bug Tracking System built with **Django** and **MySQL** that helps teams create, assign, track, and resolve software bugs efficiently through a structured workflow.

![Django](https://img.shields.io/badge/Django-4.2-green)
![MySQL](https://img.shields.io/badge/MySQL-8.0-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.1-purple)
![Python](https://img.shields.io/badge/Python-3.10+-yellow)
![License](https://img.shields.io/badge/License-MIT-red)

---

## 📌 Features

- ✅ **Complete CRUD Operations**: Create, Read, Update, Delete bugs
- ✅ **4-Stage Issue Workflow**: Open → In Progress → Resolved → Closed
- ✅ **User Authentication**: Register, Login, Logout
- ✅ **Role-Based Access Control**: Only creators/admins can edit or delete
- ✅ **Interactive Dashboard**: Real-time charts (Status & Priority Distribution)
- ✅ **Advanced Search & Filter**: Search by title; filter by status, priority, assignee
- ✅ **Bug Assignment**: Assign bugs to team members
- ✅ **Comments System**: Collaborate through comments on bugs
- ✅ **Pagination**: Clean paginated bug list
- ✅ **Responsive UI**: Bootstrap 5 with a modern gradient design
- ✅ **Marquee Announcement Bar**: Scrolling ticker with live bug statistics
- ✅ **Clickable Dashboard Cards**: Quick drill-down into filtered bugs

---

## 🛠️ Tech Stack

| Category        | Technology                       |
|-----------------|----------------------------------|
| Backend         | Python 3.10+, Django 4.2         |
| Database        | MySQL 8.0                        |
| Frontend        | HTML5, CSS3, Bootstrap 5, JavaScript |
| Charts          | Chart.js                         |
| Icons           | Font Awesome 6                   |
| Version Control | Git & GitHub                     |

---

## 📂 Project Structure

```text
bug_tracking_system/
│
├── bug_tracking_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── bugs/
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── home.html
│   │   ├── bugs/
│   │   │   ├── bug_list.html
│   │   │   ├── bug_detail.html
│   │   │   ├── bug_form.html
│   │   │   ├── bug_confirm_delete.html
│   │   │   └── filtered_bugs.html
│   │   └── registration/
│   │       ├── login.html
│   │       └── register.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- MySQL 8.0 or higher
- pip (Python package manager)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/bug-tracking-system.git
cd bug-tracking-system
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create the MySQL Database

```sql
CREATE DATABASE bug_tracking_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 5️⃣ Configure the Database

Update `bug_tracking_system/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bug_tracking_db',
        'USER': 'your_mysql_user',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

> ⚠️ Never commit real database credentials. Use environment variables or a `.env` file for production.

### 6️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7️⃣ Create a Superuser

```bash
python manage.py createsuperuser
```

### 8️⃣ Run the Server

```bash
python manage.py runserver
```

Open your browser and visit: **http://127.0.0.1:8000/**

---

## 📸 Screenshots

### 🏠 Home Page
![Home Page](screenshots/home.png)

### 📊 Dashboard
![Dashboard](screenshots/dashboard.png)

### 📝 Bug List
![Bug List](screenshots/bug_list.png)

### 🔍 Bug Details
![Bug Details](screenshots/bug_detail.png)

### 📈 Status Distribution Chart
![Status Chart](screenshots/charts.png)

> Create a `screenshots/` folder in the repo root and add your images with the file names above.

---

## 🎯 Workflow

```text
┌─────────┐    ┌─────────────┐    ┌──────────┐    ┌────────┐
│  OPEN   │───▶│ IN PROGRESS │───▶│ RESOLVED │───▶│ CLOSED │
└─────────┘    └─────────────┘    └──────────┘    └────────┘
```

| Status      | Description                  | Color     |
|-------------|------------------------------|-----------|
| Open        | Newly created, not yet assigned | 🟡 Yellow |
| In Progress | Actively being worked on     | 🔵 Blue   |
| Resolved    | Fixed, pending verification  | 🟢 Green  |
| Closed      | Verified and archived        | ⚫ Gray   |

---

## 🎨 Priority Levels

| Priority | Description                | Color        |
|----------|----------------------------|--------------|
| Critical | System-breaking issue      | 🔴 Dark Red  |
| High     | Major functionality broken | 🔴 Red       |
| Medium   | Minor feature issue        | 🟡 Yellow    |
| Low      | Cosmetic or enhancement    | 🟢 Green     |

---

## 🔗 URL Routes

| Method   | URL                              | Description          |
|----------|----------------------------------|----------------------|
| GET      | `/`                              | Home page            |
| GET/POST | `/register/`                     | User registration    |
| GET/POST | `/login/`                        | User login           |
| GET      | `/logout/`                       | User logout          |
| GET      | `/dashboard/`                    | Dashboard with charts |
| GET      | `/bugs/`                         | List all bugs        |
| GET/POST | `/bugs/create/`                  | Create new bug       |
| GET      | `/bugs/<id>/`                    | Bug detail           |
| GET/POST | `/bugs/<id>/update/`             | Update bug           |
| GET/POST | `/bugs/<id>/delete/`             | Delete bug           |
| GET      | `/bugs/<id>/status/<status>/`    | Change status        |
| GET      | `/filter/<status>/`              | Filter by status     |

---

## 📦 Requirements

```text
Django==4.2.7
mysqlclient==2.2.0
Pillow==10.1.0
django-crispy-forms==2.1
crispy-bootstrap5==0.7
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 💡 Usage

**Creating a Bug**
1. Log in to your account
2. Click **Create New Bug** on the dashboard or sidebar
3. Fill in title, description, priority, and assignee
4. Click **Save**

**Updating Bug Status**
1. Open any bug detail page
2. Click the status button (Open / In Progress / Resolved / Closed)
3. The status updates instantly

**Searching Bugs**
1. Go to the **All Bugs** page
2. Use the search bar and filters (status, priority, assignee)
3. Click **Apply Filters**

**Viewing Analytics**
1. Visit the **Dashboard**
2. View the Status Distribution (pie chart)
3. View the Priority Distribution (bar chart)
4. Click a statistic card to drill down

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/AmazingFeature`
3. Commit your changes: `git commit -m 'Add AmazingFeature'`
4. Push to the branch: `git push origin feature/AmazingFeature`
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Your Name**

- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [Your Name](https://linkedin.com/in/your-profile)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5](https://getbootstrap.com/)
- [Chart.js](https://www.chartjs.org/)
- [Font Awesome](https://fontawesome.com/)

---

## ⭐ Show Your Support

If you found this project helpful, please give it a ⭐ on GitHub!

## 📊 Project Stats

![Stars](https://img.shields.io/github/stars/your-username/bug-tracking-system?style=social)
![Forks](https://img.shields.io/github/forks/your-username/bug-tracking-system?style=social)
![Issues](https://img.shields.io/github/issues/your-username/bug-tracking-system)

---

Made with ❤️ using Django & MySQL
