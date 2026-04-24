# 🚀 Full Stack FastAPI Application — Enhanced

> Enhanced by **Aathira Raghavan** | Software Engineer
> 📍 Tempe, AZ | 📧 avazaiel99@gmail.com | [LinkedIn](#)

---

## 📌 About This Project

This is an enhanced version of the official
[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template).

While the base template provides a solid foundation, I extended it with
custom features focused on **system observability**, **API reliability**,
and **production-grade health monitoring** — skills directly applicable
to real-world distributed systems.

---

## ✨ What I Enhanced

| Enhancement | Description |
|---|---|
| 🏥 **Custom Health Check API** | Built `/api/v1/utils/health` endpoint with real-time DB monitoring |
| 🗄️ **Database Connectivity Check** | Live PostgreSQL status reporting via SessionDep + SQLModel |
| 📄 **Swagger Documentation** | Fully documented new endpoints with descriptions and tags |
| 🐳 **Docker Microservices** | Validated and ran 6 containerized services end-to-end |

---

## 🏥 Health Check API — My Key Contribution

The most significant enhancement is the **Detailed Health Check endpoint**
that monitors real-time system status:

### Endpoint

GET /api/v1/utils/health

### Sample Response
```json
{
  "status": "healthy",
  "api": "online",
  "database": "healthy",
  "version": "1.0.0",
  "author": "Aathira Raghavan"
}
```

### Why This Matters
- Enables **instant system status visibility** without accessing logs
- Monitors **live PostgreSQL connectivity** on every request
- Follows **production observability best practices** used at scale
- Reduces **mean time to detect failures** in distributed systems

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, FastAPI, SQLModel |
| **Frontend** | React.js, TypeScript |
| **Database** | PostgreSQL |
| **Containerization** | Docker, Docker Compose |
| **Authentication** | JWT, OAuth2 |
| **API Docs** | Swagger UI / OpenAPI |
| **CI/CD** | GitHub Actions |
| **AI Tools** | Claude, ChatGPT (used for debugging & design) |

---

## 🚀 How to Run Locally

### Prerequisites
- Docker Desktop installed and running
- Git installed

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/full-stack-fastapi-enhanced.git
cd full-stack-fastapi-enhanced

# 2. Start all services
docker compose up -d

# 3. Open in browser
# Frontend:  http://localhost:5173
# API Docs:  http://localhost:8000/docs
# Database:  http://localhost:8080
```

### Default Login
- **Email:** `admin@example.com`
- **Password:** `changethis`

---

## 📊 Architecture Overview

┌─────────────────────────────────────────┐
│           Docker Compose                │
│                                         │
│  ┌──────────┐     ┌──────────────────┐  │
│  │ Frontend │────▶│ Backend (FastAPI) │  │
│  │ React.js │     │ + Health Check   │  │
│  └──────────┘     └────────┬─────────┘  │
│                            │            │
│                   ┌────────▼─────────┐  │
│                   │   PostgreSQL DB   │  │
│                   └──────────────────┘  │
└─────────────────────────────────────────┘

---

## 🔗 API Endpoints

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| `GET` | `/api/v1/utils/health` | **Custom** Detailed Health Check | ❌ |
| `GET` | `/api/v1/utils/health-check/` | Basic Health Check | ❌ |
| `POST` | `/api/v1/utils/test-email/` | Send Test Email | ✅ Superuser |
| `POST` | `/api/v1/login/access-token` | Login | ❌ |
| `GET` | `/api/v1/users/` | List Users | ✅ |
| `GET` | `/api/v1/items/` | List Items | ✅ |

---

## 👩‍💻 About the Developer

**Aathira Raghavan** — Software Engineer with 4+ years of experience
building scalable distributed systems and AI-augmented engineering workflows.

- 🔗 [LinkedIn](http://www.linkedin.com/in/aathiravr)

---

## 📄 License
MIT License — Original template by [tiangolo](https://github.com/tiangolo)