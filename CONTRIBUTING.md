# Contributing to SQL Injection Lab 🤝

Thank you for your interest in contributing to the **SQL Injection Lab**! This document provides guidelines and information for contributors.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Security Guidelines](#security-guidelines)
- [Testing](#testing)
- [Documentation](#documentation)
- [Questions or Problems?](#questions-or-problems)

---

## 📜 Code of Conduct

### Our Pledge

We as members, contributors, and leaders pledge to make participation in our community a harassment-free experience for everyone, regardless of age, body size, visible or invisible disability, ethnicity, sex characteristics, gender identity and expression, level of experience, education, socio-economic status, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

Examples of behavior that contributes to a positive environment for our community include:

- ✅ Using welcoming and inclusive language
- ✅ Being respectful of differing opinions and viewpoints
- ✅ Gracefully accepting constructive criticism
- ✅ Focusing on what is best for the community
- ✅ Showing empathy towards other community members

Examples of unacceptable behavior include:

- ❌ The use of sexualized language or imagery, and sexual attention or advances
- ❌ Trolling, insulting or derogatory comments, and personal or political attacks
- ❌ Public or private harassment
- ❌ Publishing others' private information without explicit permission
- ❌ Other conduct which could reasonably be considered inappropriate

---

## 🤔 How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

#### Bug Report Template

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. Ubuntu 20.04]
 - Python Version: [e.g. 3.11]
 - Django Version: [e.g. 4.2.7]
 - Docker Version: [e.g. 20.10]

**Additional context**
Add any other context about the problem here.
```

### 💡 Suggesting Enhancements

If you have a suggestion for a new feature or enhancement, please use the enhancement template:

#### Enhancement Template

```markdown
**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is.

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.
```

### 🔧 Code Contributions

We welcome code contributions! Here are some areas where you can help:

- **New SQL Injection Techniques**: Add new vulnerable endpoints
- **Security Improvements**: Enhance the educational value
- **Documentation**: Improve README, add tutorials
- **Bug Fixes**: Fix existing issues
- **Testing**: Add more test cases
- **UI/UX**: Improve the user interface
- **Docker**: Optimize containerization
- **Multi-language Support**: Add translations

---

## 🛠️ Development Setup

### Prerequisites

- Python 3.11+
- Git
- Docker (optional, for containerized development)
- Virtual environment tool (venv, conda, etc.)

### Local Development Setup

1. **Fork and Clone**
```bash
git clone https://github.com/0xbthn/sql-injection-lab.git
cd sql-injection-lab
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If available
```

4. **Setup Database**
```bash
python manage.py migrate
python manage.py seed_sqli1
python manage.py seed_sqli2
python manage.py seed_sqli3
```

5. **Run Development Server**
```bash
python manage.py runserver
```

### Docker Development Setup

```bash
# Build and run with Docker
docker-compose up --build

# Run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f
```

---

## 🔄 Pull Request Process

### Before Submitting a PR

1. **Check Existing Issues**: Make sure your issue/feature isn't already being worked on
2. **Create an Issue**: If it's a new feature or significant change, create an issue first
3. **Fork the Repository**: Create your own fork of the project
4. **Create a Feature Branch**: Use a descriptive branch name
   ```bash
   git checkout -b feature/amazing-feature
   # or
   git checkout -b fix/bug-description
   ```

### Making Changes

1. **Follow Coding Standards**: See the [Coding Standards](#coding-standards) section
2. **Write Tests**: Add tests for new functionality
3. **Update Documentation**: Update README, docstrings, or other docs as needed
4. **Test Your Changes**: Make sure everything works locally

### Submitting the PR

1. **Commit Your Changes**: Use clear, descriptive commit messages
   ```bash
   git add .
   git commit -m "Add new SQL injection technique for time-based attacks"
   ```

2. **Push to Your Fork**
   ```bash
   git push origin feature/amazing-feature
   ```

3. **Create Pull Request**: Use the PR template and provide:
   - Clear description of changes
   - Link to related issues
   - Screenshots (if UI changes)
   - Test results

### PR Review Process

- ✅ All CI checks must pass
- ✅ Code review approval required
- ✅ Documentation updated
- ✅ Tests added/updated
- ✅ Security review (for new features)

---

## 📝 Coding Standards

### Python Code Style

- **PEP 8**: Follow Python style guide
- **Line Length**: Maximum 88 characters (Black formatter)
- **Docstrings**: Use Google or NumPy style docstrings
- **Type Hints**: Use type hints for function parameters and return values

### Django Best Practices

- **Models**: Use descriptive field names and add help_text
- **Views**: Keep views simple, move logic to services
- **URLs**: Use descriptive URL patterns
- **Templates**: Use template inheritance and keep templates simple

### Code Example

```python
from typing import Optional, List
from django.db import models
from django.http import HttpRequest, HttpResponse


class User(models.Model):
    """User model for SQL injection testing."""
    
    username = models.CharField(
        max_length=100,
        unique=True,
        help_text="Username for authentication"
    )
    password = models.CharField(
        max_length=255,
        help_text="Hashed password"
    )
    email = models.EmailField(
        blank=True,
        help_text="User email address"
    )
    
    def __str__(self) -> str:
        return self.username


def vulnerable_login_view(request: HttpRequest) -> HttpResponse:
    """
    Vulnerable login view for educational purposes.
    
    Args:
        request: HTTP request object
        
    Returns:
        HTTP response with login result
        
    Note:
        This view is intentionally vulnerable for educational purposes.
        DO NOT use in production!
    """
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        
        # Intentionally vulnerable query for educational purposes
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        
        # ... rest of the implementation
    
    return render(request, 'login.html')
```

### File Naming

- **Python Files**: Use snake_case (e.g., `sql_injection_lab.py`)
- **Template Files**: Use snake_case (e.g., `login_form.html`)
- **CSS/JS Files**: Use kebab-case (e.g., `main-styles.css`)

---

## 🔒 Security Guidelines

### Important Security Notes

⚠️ **This project is for EDUCATIONAL PURPOSES ONLY!**

- **Never** use vulnerable code in production
- **Never** deploy this to public servers
- **Always** test in isolated environments
- **Always** add security warnings to new vulnerable code

### Adding New Vulnerabilities

When adding new SQL injection vulnerabilities:

1. **Clear Documentation**: Document the vulnerability type and purpose
2. **Educational Value**: Ensure it teaches a specific concept
3. **Isolation**: Keep vulnerabilities isolated from each other
4. **Warnings**: Add clear warnings about educational use only

### Example Vulnerability Addition

```python
# views.py
def new_sqli_vulnerability(request):
    """
    Time-based SQL injection vulnerability for educational purposes.
    
    WARNING: This is intentionally vulnerable for educational purposes.
    DO NOT use in production environments!
    
    Educational Goal: Demonstrate time-based SQL injection techniques
    """
    if request.method == 'POST':
        user_input = request.POST.get('input', '')
        
        # Intentionally vulnerable query
        query = f"SELECT * FROM users WHERE id = {user_input}"
        
        # ... implementation
```

---

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test appsqli1

# Run with coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Generate HTML report
```

### Writing Tests

- **Test Coverage**: Aim for at least 80% code coverage
- **Test Names**: Use descriptive test method names
- **Test Isolation**: Each test should be independent
- **Mock External Services**: Don't rely on external services

### Test Example

```python
# tests.py
from django.test import TestCase, Client
from django.urls import reverse
from .models import User


class SQLInjectionTestCase(TestCase):
    """Test cases for SQL injection vulnerabilities."""
    
    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.user = User.objects.create(
            username='testuser',
            password='testpass123'
        )
    
    def test_boolean_based_injection(self):
        """Test boolean-based SQL injection vulnerability."""
        payload = "admin' AND 1=1--"
        
        response = self.client.post(reverse('vulnerable_login'), {
            'username': payload,
            'password': 'anything'
        })
        
        # Verify the vulnerability exists (should not raise an exception)
        self.assertEqual(response.status_code, 200)
    
    def test_union_based_injection(self):
        """Test union-based SQL injection vulnerability."""
        payload = "admin' UNION SELECT 1,2,3--"
        
        response = self.client.post(reverse('vulnerable_search'), {
            'query': payload
        })
        
        # Verify the vulnerability exists
        self.assertEqual(response.status_code, 200)
```

---

## 📚 Documentation

### Documentation Standards

- **README Updates**: Update README for new features
- **Code Comments**: Add comments for complex logic
- **Docstrings**: Use proper docstrings for all functions/classes
- **API Documentation**: Document any new APIs

### Documentation Checklist

- [ ] README.md updated
- [ ] Code comments added
- [ ] Docstrings written
- [ ] API documentation updated
- [ ] Screenshots added (if UI changes)
- [ ] Installation instructions updated

---

## ❓ Questions or Problems?

### Getting Help

- **GitHub Issues**: Create an issue for bugs or questions
- **Discussions**: Use GitHub Discussions for general questions
- **Email**: Contact maintainers directly for sensitive issues

### Communication Guidelines

- **Be Respectful**: Treat everyone with respect
- **Be Patient**: Maintainers are volunteers
- **Be Clear**: Provide clear, detailed information
- **Be Helpful**: Help others when you can

---

## 🎉 Recognition

### Contributors

We appreciate all contributions! Contributors will be recognized in:

- **README.md**: List of contributors
- **GitHub Contributors**: Automatic GitHub recognition
- **Release Notes**: Credit in release announcements

### Types of Contributions

- **Code**: Bug fixes, new features, improvements
- **Documentation**: README updates, tutorials, guides
- **Testing**: Bug reports, test cases, CI improvements
- **Community**: Helping others, answering questions
- **Design**: UI/UX improvements, graphics

---

## 📄 License

By contributing to SQL Injection Lab, you agree that your contributions will be licensed under the MIT License.

---

<div align="center">

**Thank you for contributing to the security community! 🛡️**

[![Contributors](https://img.shields.io/github/contributors/0xbthn/sql-injection-lab)](https://github.com/0xbthn/sql-injection-lab/graphs/contributors)
[![Issues](https://img.shields.io/github/issues/0xbthn/sql-injection-lab)](https://github.com/0xbthn/sql-injection-lab/issues)
[![Pull Requests](https://img.shields.io/github/issues-pr/0xbthn/sql-injection-lab)](https://github.com/0xbthn/sql-injection-lab/pulls)

</div>
