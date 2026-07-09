# 💬 Django Real-Time Chat Application

A modern real-time chat application built with **Django**, **Django Channels**, and **WebSockets**. This project allows users to register, log in, chat privately, and share images and files through a clean, responsive interface.

---

## 🚀 Features

- 🔐 User Authentication (Register, Login, Logout)
- 👤 User Dashboard
- 💬 One-to-One Private Chat
- ⚡ Real-Time Messaging using Django Channels & WebSockets
- 📎 File Sharing
- 🖼️ Image Sharing
- 🎨 Responsive UI with Bootstrap 5
- 📂 Media File Support
- 🔒 Secure Authentication using Django's built-in User model

---

## 🛠️ Built With

- Python 3
- Django 6
- Django Channels
- Daphne (ASGI Server)
- SQLite3
- Bootstrap 5
- HTML5
- CSS3
- JavaScript
- WebSockets

---

## 📁 Project Structure

```
chat_project/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── chat/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── consumers.py
│   ├── routing.py
│   └── templates/
│
├── media/
│   ├── chat_files/
│   ├── chat_images/
│   └── profile_pics/
│
├── static/
│
├── templates/
│
├── manage.py
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/django-chat-app.git

cd django-chat-app
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create a superuser

```bash
python manage.py createsuperuser
```

### Run the development server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

---

## 📷 Screenshots

You can add screenshots here after uploading them.

Example:

```
screenshots/
    login.png
    dashboard.png
    chat.png
```

---

## 📌 Future Improvements

- 👥 Group Chats
- 🌙 Dark Mode
- 😊 Emoji Picker
- ✔️ Read Receipts
- 🟢 Online/Offline Status
- 🔔 Notifications
- ✍️ Typing Indicator
- 📱 Mobile Responsive Improvements

---

## 🎯 Learning Outcomes

This project demonstrates:

- Django Authentication
- Django Models
- Template Inheritance
- Django Channels
- WebSocket Communication
- File Upload Handling
- Media Management
- Bootstrap UI Development
- CRUD Operations
- Real-Time Web Applications

---

👨‍💻 Author

Gayatri

GitHub: https://github.com/gayatri-git24/

LinkedIn: https://www.linkedin.com/in/gayatri-undefined-a490553b8/

---

 📄 License

This project is open source and available under the MIT License.
