# 🚀 Flask Boilerplate

A simple Flask project with structured logging, testing, Docker, and linting.

---

## 🧰 What's Included

- 🟦 Flask app factory structure
- ✅ Health check route
- 🧪 Unit testing with Pytest
- 🐳 Docker & Docker Compose support
- 🧹 Black, Ruff, Mypy
- 🔧 Logger setup
- ✅ GitHub CODEOWNERS + PR template

---

## 📦 Setup

```bash
git clone https://github.com/your-org/flask-boilerplate.git
cd flask-boilerplate
cp .env.example .env
docker-compose up --build
```

## 🧪 Run Tests

```bash
pytest
```

## 💅 Run Linter

```bash
pre-commit run --all-files
```

---

## 📁 Structure

```
.
├── app/
│   ├── routes/
│   ├── core/
│   └── __init__.py
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .github/
├── README.md
```
