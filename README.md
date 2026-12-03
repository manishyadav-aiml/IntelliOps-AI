# IntelliOps AI
### Intelligent IT Incident Detection & Root Cause Analysis Platform

<p align="center">
  <img src="https://img.shields.io/badge/Full%20Stack-Application-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/AI%2FML-Powered-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Deployment-Render-success?style=for-the-badge&logo=render" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://img.shields.io/github/last-commit/manishyadav-aiml/IntelliOps-AI" />
  <img src="https://img.shields.io/github/stars/manishyadav-aiml/IntelliOps-AI?style=social" />
  <img src="https://img.shields.io/github/forks/manishyadav-aiml/IntelliOps-AI?style=social" />
  <img src="https://img.shields.io/github/languages/top/manishyadav-aiml/IntelliOps-AI" />
</p>

<p align="center">
  <a href="https://intelliops-web.onrender.com/">
   <img src="https://img.shields.io/badge/LIVE_DEMO-OPEN_APPLICATION-2ea44f?style=for-the-badge" />
  </a>
  <a href="https://intelliops-api-rz05.onrender.com/docs">
    <img src="https://img.shields.io/badge/📘_API-Documentation-blue?style=for-the-badge" />
  </a>
  <a href="https://github.com/manishyadav-aiml/IntelliOps-AI">
    <img src="https://img.shields.io/badge/💻_GitHub-Source_Code-black?style=for-the-badge&logo=github" />
  </a>
</p>

---

IntelliOps AI is a full-stack incident intelligence application that turns application logs into structured operational evidence.

It combines log ingestion, parsing, machine learning-based anomaly detection, incident management, root-cause evidence, document retrieval, and reporting in one interface.

> > **Live Demo Notice:** The full-stack application is hosted on Render. Free instances may sleep after inactivity, so the first request can take longer. The optional Gemini-powered investigation endpoint is currently unavailable in the deployed environment. Google's API returned a `400 FAILED_PRECONDITION` error indicating that the API request location is unsupported. The exact deployment-side cause has not been independently established. Core log processing, anomaly detection, incident management, and root-cause evidence workflows remain available independently of this integration.

---

## 🚀 Demo Links

| Resource | Link | Description |
|---|---|---|
| 🌐 Live Application | [Open IntelliOps AI](https://intelliops-web.onrender.com/) | Full-stack deployed application |
| ❤️ Backend Health | [API Health Check](https://intelliops-api-rz05.onrender.com/api/v1/health) | Backend service health endpoint |
| 📘 API Documentation | [Swagger UI](https://intelliops-api-rz05.onrender.com/docs) | Interactive API documentation |
| 💻 GitHub Repository | [View Source Code](https://github.com/manishyadav-aiml/IntelliOps-AI) | Project source code and documentation |
| 🖥️ Static UI Preview | [GitHub Pages](https://manishyadav-aiml.github.io/IntelliOps-AI/) | Static frontend portfolio preview |

**Deployment clarification:** The Render application is the full-stack demo connected to the backend and database. The GitHub Pages preview is a separate static presentation and is not connected to the production backend or database.

---

## Screenshots

| Dashboard | Log management |
|---|---|
| ![Dashboard](docs/screenshots/01-dashboard.png) | ![Log management](docs/screenshots/02-log-management.png) |

| Anomaly detection | Incident management |
|---|---|
| ![Anomaly detection](docs/screenshots/03-anomaly-detection.png) | ![Incident management](docs/screenshots/04-incident-management.png) |

| Root-cause evidence | Reports |
|---|---|
| ![Root-cause evidence](docs/screenshots/05-root-cause-evidence.png) | ![Reports](docs/screenshots/06-reports.png) |

> **Note:** Screenshots use sample project data. The Gemini-powered investigation feature is not shown because its production API integration is currently unavailable.
---


## 🎯 Problem Statement

Modern applications generate large volumes of operational logs. When failures occur, engineers must identify abnormal behavior, determine affected services, assess incident severity, and investigate potential root causes.

Manually analyzing logs across different tools can make incident detection and troubleshooting time-consuming.

**IntelliOps AI** addresses this problem by providing a centralized platform for log analysis, anomaly detection, incident management, and evidence-based investigation.

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| 📂 Log Ingestion | Upload and validate application log files |
| 🔍 Log Parsing | Parse supported log formats and extract structured events |
| 🧩 Template Extraction | Group recurring log messages into reusable templates |
| 🤖 Anomaly Detection | Detect unusual activity using Isolation Forest, Local Outlier Factor, and statistical fallback methods |
| 🔗 Incident Grouping | Group related anomalous activity into incidents |
| 🚨 Severity Classification | Assign explainable P1–P4 incident severity levels |
| 🔬 Root-Cause Investigation | Surface supporting evidence such as affected services, earliest observed errors, and changes in error activity |
| 🔄 Similar Incident Retrieval | Retrieve related historical incidents |
| 📚 Document Retrieval | Ingest supported documents and retrieve relevant passages |
| 📋 Incident Lifecycle | Track incidents through investigation, mitigation, and resolution |
| 📊 Reporting | Export incident reports in PDF, CSV, and JSON formats |
| 🔐 Authentication | JWT-based authentication and per-user resource isolation |
| ✨ AI Investigation | Optional Gemini-powered structured investigation suggestions; currently unavailable in the deployed environment |

> **Important:** Root-cause output provides supporting evidence, not proof of causation. AI-generated suggestions require human review and are not automatically executed.

---

## ⚙️ Production Workflow

The application follows this operational workflow:

1. **User Authentication** — Users sign in to access the platform.
2. **Log Upload** — Users upload application log files.
3. **Log Validation** — The backend validates and parses uploaded files.
4. **Template Extraction** — Recurring log messages are normalized and grouped.
5. **Feature Engineering** — Events are aggregated into time-window-based features.
6. **Anomaly Detection** — The ML pipeline identifies unusual activity.
7. **Incident Creation** — Related anomalies are grouped into incidents and assigned severity.
8. **Root-Cause Investigation** — The application presents supporting evidence, affected services, timestamps, and error patterns.
9. **Human Review** — Engineers review findings, update incident status, and add investigation notes.
10. **Report Generation** — Incident information can be exported for documentation and follow-up.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> FE[React + TypeScript Frontend]
    FE -->|REST API + JWT| API[FastAPI Backend]

    API --> AUTH[Authentication and Authorization]

    AUTH --> INGEST[Log Ingestion and Validation]
    INGEST --> PARSE[Log Parsing and Template Extraction]
    PARSE --> FEATURES[Feature Engineering]
    FEATURES --> ML[Anomaly Detection]

    ML --> INC[Incident Grouping and Severity]
    INC --> RCA[Root-Cause Evidence]
    INC --> SIM[Similar Incident Retrieval]

    AUTH --> DOCS[Document Ingestion and Retrieval]

    RCA --> REVIEW[Human Investigation and Review]
    DOCS --> REVIEW

    INC --> REPORTS[PDF / CSV / JSON Reports]

    API --> DB[(PostgreSQL)]
    INC --> DB
    DOCS --> DB

    RCA -. Optional Provider Integration .-> GEMINI[Google Gemini API]
```

---

## 🛠️ Technology Stack

### Frontend

<p>
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" />
</p>

### Backend

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge" />
</p>

### AI / Machine Learning and Data Processing

<p>
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
</p>

### Database, Retrieval and Deployment

<p>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/FAISS-00599C?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</p>

### Testing

<p>
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" />
  <img src="https://img.shields.io/badge/Vitest-6E9F18?style=for-the-badge&logo=vitest&logoColor=white" />
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white" />
</p>

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS, Recharts |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy |
| Database | PostgreSQL, Alembic |
| Data Processing | NumPy, pandas |
| Machine Learning | scikit-learn |
| Log Processing | Drain3, Regular Expressions |
| Retrieval | Sentence Transformers, FAISS, NumPy |
| Generative AI | Google Gemini API |
| Authentication | JWT, bcrypt |
| Testing | pytest, HTTPX, Vitest, React Testing Library, Playwright |
| Deployment | Docker, Render, Neon PostgreSQL |
| Version Control / CI | Git, GitHub, GitHub Actions |

---

## 🧪 Verification and Known Limitations

### Latest Recorded Verification

| Verification | Result |
|---|---|
| Backend test suite | **275 passed, 1 warning** |
| Verification date | 2 December 2026 |
| Production log upload | Exercised |
| Log processing | Exercised |
| Anomaly detection | Exercised |
| Incident creation and details | Exercised |
| Root-cause evidence | Exercised |
| Gemini production investigation | Currently unavailable |

The backend test result represents a local test run. Frontend test and end-to-end results previously documented in the repository should be treated as historical until rerun against the current commit.

### Known Limitations

- **Gemini API:** The deployed investigation endpoint returned Google's `400 FAILED_PRECONDITION` error related to API request location. Live Gemini investigation is not currently a verified production feature.
- **Model Evaluation:** Synthetic model evaluation does not establish real-world anomaly detection accuracy.
- **Benchmarking:** Evaluation against LogHub/HDFS datasets remains outstanding.
- **Background Processing:** Background jobs and rate limiting have deployment-scope limitations documented in the repository.
- **Security:** An independent security audit has not been completed.

> IntelliOps AI is a portfolio and demonstration application. It should not be represented as a production-ready enterprise incident response system.

---

## 💻 Run Locally

### Prerequisites

- Python 3.11 or newer
- Node.js and npm
- PostgreSQL
- Git
- Docker (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/manishyadav-aiml/IntelliOps-AI.git
cd IntelliOps-AI
```

### 2. Configure the Backend

Open a terminal in the project root:

```powershell
cd backend

python -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements-dev.txt

Copy-Item .env.example .env
```

Configure the required environment variables in `backend/.env`, including:

- Database connection URL
- Strong JWT secret
- Optional Gemini API key

Keep all secrets out of Git.

### 3. Run Database Migrations

From the backend directory:

```powershell
alembic upgrade head
```

### 4. Start the Backend Server

```powershell
uvicorn app.main:app --reload --port 8000
```

Backend:

`http://localhost:8000`

Interactive API documentation:

`http://localhost:8000/docs`

### 5. Configure the Frontend

Open a second terminal from the repository root:

```powershell
cd frontend

npm install

Copy-Item .env.example .env
```

Configure the API base URL in `frontend/.env`:

```dotenv
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

### 6. Start the Frontend

```powershell
npm run dev
```

Frontend:

`http://localhost:5173`

### 7. Optional Gemini Configuration

Configure the Gemini API key only in the backend environment:

```dotenv
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_supported_model_id
```

Never expose API keys in frontend variables, screenshots, GitHub commits, or public documentation.

Provider availability depends on Google's supported locations and the network location from which the backend makes the request.

### 8. Sample Data

The repository includes sample log and document data under the `data/` directory.

Use these files to exercise the log ingestion, analysis, and document retrieval workflows.

### 9. Diagnostics and Testing

From the repository root:

```powershell
python scripts/doctor.py

python scripts/smoke_test.py http://localhost:8000
```

**Backend tests:**

```powershell
cd backend
pytest -q
```

**Frontend checks:**

```powershell
cd frontend

npm run lint
npm test
npm run build
npm run e2e
```

---

## 📁 Repository Structure

```text
IntelliOps-AI/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── services/
│   │   ├── models/
│   │   ├── parsers/
│   │   ├── ml/
│   │   ├── rag/
│   │   └── ai/
│   ├── alembic/
│   └── tests/
│
├── frontend/
│   ├── src/
│   ├── tests/
│   └── e2e/
│
├── data/
│   ├── sample_logs/
│   └── sample_documents/
│
├── docs/
│   └── screenshots/
│
├── experiments/
├── scripts/
├── docker-compose.yml
├── render.yaml
└── README.md
```

---

## 📚 Further Documentation

Explore the `docs/` directory for additional project documentation, including:

- System architecture
- API documentation
- Database design
- Machine learning methodology
- Retrieval-Augmented Generation (RAG)
- Testing strategy
- Security considerations
- Known limitations

---

## 👨‍💻 Author

**Manish Kumar Yadav**

 B.Tech — Computer Science Engineering (AI & ML)

- GitHub: [@manishyadav-aiml](https://github.com/manishyadav-aiml)
- Project: [IntelliOps AI](https://github.com/manishyadav-aiml/IntelliOps-AI)

---

## 📄 License

MIT License — see [LICENSE](LICENSE).