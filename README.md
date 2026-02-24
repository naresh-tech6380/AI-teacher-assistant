# AI Teacher Assistant

> An AI-powered platform that helps teachers generate professional academic materials — assignments, question papers, and lesson plans — in seconds using Google Gemini AI.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688?style=flat&logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-14-000000?style=flat&logo=next.js&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=flat&logo=typescript&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-4285F4?style=flat&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## Overview

**AI Teacher Assistant** is a full-stack web application built for educators. It automates the creation of structured, classroom-ready academic documents by leveraging the Google Gemini large language model. All generated content follows a strict professional academic format aligned with Bloom's Taxonomy and real institutional standards.

### What it generates

- **Assignments** — Structured with learning objectives, graded sections (short answer, long answer, critical thinking), and an evaluation rubric
- **Question Papers** — Formally formatted examination papers with objective, short answer, long answer, and analytical sections
- **Lesson Plans** — Complete plans including teaching methodology, guided practice, differentiation strategies, and assessment

---

## Features

- AI content generation powered by **Google Gemini 2.5 Flash**
- Professionally formatted output — no bullet symbols, no casual language, CAPITAL section headers
- Bloom's Taxonomy aligned question progression
- Marks clearly stated per question
- Print-ready, institutionally formatted documents
- JWT-based teacher authentication
- Full CRUD for assignments, question papers, and lesson plans
- Responsive, modern UI built with Next.js and Tailwind CSS
- Swagger / OpenAPI documentation included

---

## Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| Python 3.11+ | Core language |
| FastAPI | REST API framework |
| SQLAlchemy | ORM / database layer |
| SQLite | Development database |
| Google Gemini API | AI content generation |
| JWT (python-jose) | Authentication |
| Uvicorn | ASGI server |

### Frontend
| Technology | Purpose |
|---|---|
| Next.js 14 | React framework (App Router) |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| React Hook Form | Form management |
| Zod | Schema validation |
| Axios | HTTP client |

---

## Project Structure

```
teacher-chatbot/
├── backend/
│   ├── main.py                  # FastAPI application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment variable template
│   ├── Dockerfile               # Backend container definition
│   ├── api/
│   │   └── routes/
│   │       ├── ai_tools.py      # AI generation endpoints
│   │       ├── assignments.py   # Assignment endpoints
│   │       ├── auth.py          # Authentication endpoints
│   │       ├── question_papers.py
│   │       └── teachers.py
│   ├── app/
│   │   └── services/
│   │       └── teacher_copilot.py  # Core AI engine (Gemini wrapper)
│   ├── core/
│   │   ├── config.py            # App settings
│   │   ├── database.py          # DB connection
│   │   ├── dependencies.py      # Auth dependencies
│   │   └── security.py          # Password / token utils
│   ├── models/                  # SQLAlchemy models
│   ├── schemas/                 # Pydantic schemas
│   └── services/                # Additional service layer
│
├── frontend/
│   ├── src/
│   │   ├── app/                 # Next.js pages (App Router)
│   │   ├── components/          # Reusable UI components
│   │   ├── contexts/            # Auth context provider
│   │   └── lib/                 # API client (Axios)
│   ├── package.json
│   ├── tailwind.config.js
│   └── next.config.js
│
├── docker-compose.yml           # Full-stack Docker setup
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- [Python 3.11+](https://www.python.org/downloads/)
- [Node.js 18+](https://nodejs.org/)
- [Google Gemini API Key](https://aistudio.google.com/app/apikey) — free to obtain

---

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-teacher-assistant.git
cd ai-teacher-assistant
```

---

### 2. Backend Setup

```bash
cd backend

# Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
copy .env.example .env      # Windows
cp .env.example .env        # macOS / Linux

# Open .env and set your GEMINI_API_KEY
```

**Start the backend server:**

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend running at: `http://localhost:8000`  
API documentation: `http://localhost:8000/docs`

---

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Frontend running at: `http://localhost:3000`

---

### 4. Environment Variables

Create a `.env` file inside the `backend/` directory based on `.env.example`:

```env
# Required — obtain from https://aistudio.google.com/app/apikey
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash

# Database
DATABASE_URL=sqlite:///./teacher_assistant.db

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_ORIGINS=["http://localhost:3000"]
```

> **Important:** Never commit your `.env` file. It is already excluded by `.gitignore`.

---

## Docker (Optional)

To run the entire stack using Docker Compose:

```bash
docker-compose up --build
```

Both backend and frontend will start automatically.

---

## API Reference

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register a new teacher account |
| POST | `/api/auth/login` | Login and receive JWT token |

### AI Generation

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/ai/generate-assignment` | Generate a structured assignment |
| POST | `/api/ai/generate-exam` | Generate a question paper / exam |
| POST | `/api/ai/generate-lesson-plan` | Generate a full lesson plan |
| GET | `/api/ai/health` | Check AI service availability |

### Assignments

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/assignments/` | List all assignments |
| POST | `/api/assignments/generate` | Create and save a new assignment |
| GET | `/api/assignments/{id}` | Retrieve a specific assignment |
| DELETE | `/api/assignments/{id}` | Delete an assignment |

### Question Papers

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/question-papers/` | List all question papers |
| POST | `/api/question-papers/generate` | Create and save a new question paper |
| GET | `/api/question-papers/{id}` | Retrieve a specific question paper |

Full interactive API documentation is available at `http://localhost:8000/docs` when the backend is running.

---

## Application Pages

| Page | Route | Description |
|------|-------|-------------|
| Landing | `/` | Home page with feature overview |
| Login | `/login` | Teacher login |
| Register | `/register` | Create a new teacher account |
| Dashboard | `/dashboard` | Main dashboard |
| Assignments | `/assignments` | View all generated assignments |
| New Assignment | `/assignments/new` | Generate a new assignment |
| Question Papers | `/question-papers` | View all question papers |
| New Question Paper | `/question-papers/new` | Generate a new exam |
| Lesson Plans | `/lesson-plans` | View all lesson plans |
| New Lesson Plan | `/lesson-plans/new` | Generate a new lesson plan |

---

## AI Output Format

All AI-generated content follows strict academic formatting rules:

- Formal academic language throughout
- Section titles in **CAPITAL LETTERS** with bold formatting
- Numbered lists only — no bullet symbols
- Marks clearly stated per question
- Bloom's Taxonomy alignment (Knowledge → Understanding → Application → Analysis → Evaluation)
- Print-ready layout suitable for institutional distribution

---

## Troubleshooting

**Backend fails to start:**
- Verify Python version: `python --version` (requires 3.11+)
- Confirm the virtual environment is activated
- Ensure `.env` file exists with a valid `GEMINI_API_KEY`
- Check that port 8000 is not in use

**Frontend fails to start:**
- Verify Node.js version: `node --version` (requires 18+)
- Run `npm install` again to restore dependencies
- Check that port 3000 is not in use

**AI content not generating:**
- Verify your Gemini API key is correct and active
- Check backend logs for API error messages
- Confirm the backend is running before using the frontend

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Author

Built for educators — to save time, improve quality, and bring AI into the classroom.
