# 💬 ChatApp

⚡ A real-time chat application built with **Next.js (frontend)** and **Django + Channels (backend)**.  
Chat with friends, join rooms, and experience blazing-fast messaging powered by **WebSockets**.

---

## 🚀 Features

- 🔥 Real-time messaging (WebSockets + Django Channels)
- 🎨 Modern frontend with **Next.js 14** + **Tailwind CSS**
- 🔐 Authentication & user management
- 👥 Public & private chat rooms
- 📨 Message history stored in **PostgreSQL**
- ⚡ Redis for WebSocket channels layer
<!-- - 🐳 Dockerized setup (frontend + backend + database) --> Not implemented
- ✅ Fully tested with unit & integration tests

---

## 🏗️ Tech Stack

### **Frontend**
- [Next.js](https://nextjs.org/) (App Router)
- [React](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- WebSocket client for real-time chat

### **Backend**
- [Django](https://www.djangoproject.com/) + [Django REST Framework](https://www.django-rest-framework.org/)
- [Django Channels](https://channels.readthedocs.io/) for WebSockets
- PostgreSQL (database)
- Redis (channels layer)

### **DevOps**
<!-- - Docker + Docker Compose --> Not implemented
<!-- - Nginx (for production reverse proxy) --> Not implemented 

---
### **Folder Structure**

- backend: Django backend with Channels
   - manage.py: Django management script
   - settingfile: Django settings file
   - chatapp: Django app for chat functionality
   - requirement.txt: Python dependencies
   - static: Static files (CSS, JS)
   - templates: HTML templates
   - migrations: Database migrations
   - models: Database models
   - views: Django views
   - urls: URL routing
   - serializers: Django REST Framework serializers
   - tests: Unit tests
   - wsgi.py: WSGI application
   - asgi.py: ASGI application
   - settings.py: Django settings
   - urls.py: URL routing
   - wsgi.py: WSGI application
   - asgi.py: ASGI application


- frontend: Next.js frontend
   - package.json: Node.js dependencies
   - next.config.js: Next.js configuration
   - src: Source code
   - app: Next.js app directory
   - components: Next.js components
   - lib: Next.js libraries
   - pages: Next.js pages
   - public: Static files
   - .env: Environment variables
   - .gitignore: Git ignore file

## 👨‍💻 Author

Made with ❤️ by Sandesh Paudel

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
