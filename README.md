# SQL Injection Lab 🚀

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/docker-ready-blue)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-4.2.7-green.svg)](https://www.djangoproject.com/)
[![Security](https://img.shields.io/badge/security-educational-orange.svg)](https://owasp.org/)

Welcome to the **SQL Injection Lab**!  
This open-source Django project is designed for hands-on learning and safe testing of SQL injection vulnerabilities.  
It features three classic SQLi scenarios: Boolean-based, Union-based, and Error-based.  
Perfect for CTFs, security training, and self-study.

---

## ⚠️ **SECURITY WARNING** ⚠️

**This project is for EDUCATIONAL PURPOSES ONLY!**

- 🚫 **NEVER** use in production environments
- 🚫 **NEVER** deploy to public servers
- 🚫 **NEVER** test against real applications
- ✅ **ONLY** use in isolated, controlled environments
- ✅ **ONLY** for learning and training purposes

---



## ✨ Features

- **🔍 Three SQL Injection Labs:** Boolean-based, Union-based, Error-based
- **🐳 Easy Docker Deployment:** Get started in seconds
- **📊 Seed Data & Migration Scripts:** Ready-to-go vulnerable environments
- **🌍 Multi-language Documentation**
- **👶 Beginner Friendly:** Step-by-step instructions
- **🏗️ Modular Django Apps:** Clean, extensible codebase
- **🔒 Isolated Environments:** Separate databases for each lab
- **📚 Comprehensive Examples:** Real-world attack scenarios

---

## 🚀 Quick Start

### 🐳 Docker Setup (Recommended)

#### Requirements
- [Docker](https://www.docker.com/) (v20.10+)
- [Docker Compose](https://docs.docker.com/compose/) (v2.0+)

#### 1. Clone the repository
```bash
git clone https://github.com/0xbthn/sql-injection-lab.git
cd sql-injection-lab
```

#### 2. Start the application
```bash
docker-compose up --build -d
```

#### 3. Access the application
Open your browser and navigate to: **http://localhost:8000**

#### 4. Stop the application
```bash
docker-compose down
```

### 🐍 Manual Setup

#### Requirements
- Python 3.11+
- pip

#### 1. Clone and setup
```bash
git clone https://github.com/0xbthn/sql-injection-lab.git
cd sql-injection-lab
pip install -r requirements.txt
```

#### 2. Initialize databases
```bash
python manage.py migrate
python manage.py seed_sqli1
python manage.py seed_sqli2
python manage.py seed_sqli3
```

#### 3. Start the server
```bash
python manage.py runserver
```

---

## 🏗️ Project Structure

```
sql-injection-lab/
├── appsqli1/              # Boolean-based SQL injection lab
│   ├── models.py          # User model
│   ├── views.py           # Vulnerable login view
│   └── urls.py            # URL routing
├── appsqli2/              # Union-based SQL injection lab
│   ├── models.py          # User model
│   ├── views.py           # Vulnerable search view
│   └── urls.py            # URL routing
├── appsqli3/              # Error-based SQL injection lab
│   ├── models.py          # User model
│   ├── views.py           # Vulnerable login view
│   └── urls.py            # URL routing
├── vulsqli1/              # Main Django project
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── home.html          # Homepage
│   └── vuln_*.html        # Vulnerable pages
├── management/            # Custom management commands
│   └── commands/          # Seed data commands
├── Dockerfile             # Docker image definition
├── docker-compose.yml     # Docker Compose configuration
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

---

## 🔧 Configuration

### Environment Variables
```bash
DEBUG=True                    # Enable debug mode
DJANGO_SETTINGS_MODULE=vulsqli1.settings
```

### Database Configuration
Each lab uses its own SQLite database for isolation:
- `appsqli1.sqlite3` - Boolean-based lab
- `appsqli2.sqlite3` - Union-based lab  
- `appsqli3.sqlite3` - Error-based lab

---

## 🐛 Troubleshooting

### Docker Issues
```bash
# Clean up containers and volumes
docker-compose down -v

# Rebuild images
docker-compose up --build --force-recreate

# Check logs
docker-compose logs -f
```

### Database Issues
```bash
# Reset migrations
python manage.py migrate --fake-initial

# Recreate seed data
python manage.py seed_sqli1
python manage.py seed_sqli2
python manage.py seed_sqli3
```

### Port Conflicts
If port 8000 is already in use:
```bash
# Change port in docker-compose.yml
ports:
  - "8001:8000"  # Use port 8001 instead
```

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### How to Contribute
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [OWASP](https://owasp.org/) for security guidelines
- [Django](https://www.djangoproject.com/) for the web framework
- [Docker](https://www.docker.com/) for containerization

---

## 📞 Support

- 📧 **Email:** 0xbthn@gmail.com
- 🐛 **Issues:** [GitHub Issues](https://github.com/0xbthn/sql-injection-lab/issues)
- 📖 **Documentation:** [Wiki](https://github.com/0xbthn/sql-injection-lab/wiki)

---

