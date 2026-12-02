# IntelliOps AI
### Intelligent IT Incident Prediction & Root Cause Analysis Platform

IntelliOps AI is a full-stack incident intelligence application that turns application logs into structured operational evidence. It combines log ingestion, parsing, anomaly detection, incident management, root-cause evidence, document retrieval, and reporting in one interface.

<p align="center">
  <a href="https://intelliops-web.onrender.com/"><strong>🌐 Open Live Application</strong></a>
  &nbsp;·&nbsp;
  <a href="https://intelliops-api-rz05.onrender.com/docs"><strong>📘 API Documentation</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/manishyadav-aiml/IntelliOps-AI"><strong>💻 Source Code</strong></a>
</p>

> **Live demo note:** The full-stack application is hosted on Render. Free instances may sleep after inactivity, so the first request can take longer. The Gemini-powered investigation endpoint is currently unavailable in the deployed environment because Google's API returned `FAILED_PRECONDITION: User location is not supported for the API use`. The core log processing, anomaly detection, incident, and evidence workflows remain separate from that optional provider integration.

---

## Demo links

| Resource | Link | What it contains |
|---|---|---|
| Live web application | [intelliops-web.onrender.com](https://intelliops-web.onrender.com/) | Deployed React application |
| Backend health | [API health endpoint](https://intelliops-api-rz05.onrender.com/api/v1/health) | Backend health response |
| Interactive API docs | [FastAPI Swagger UI](https://intelliops-api-rz05.onrender.com/docs) | API routes and schemas |
| GitHub repository | [manishyadav-aiml/IntelliOps-AI](https://github.com/manishyadav-aiml/IntelliOps-AI) | Source code and documentation |
| Static UI preview | [GitHub Pages preview](https://manishyadav-aiml.github.io/IntelliOps-AI/) | Frontend portfolio preview; not connected to the production database or API |

The Render application is the full-stack demo. The GitHub Pages preview is a separate static presentation and should not be described as the live backend-connected application.

## Screenshots

Add genuine screenshots captured from the deployed application to `docs/screenshots/` using the filenames below. Do not use fabricated dashboard figures or screenshots from a different build.

| Dashboard | Log management |
|---|---|
| ![Dashboard](docs/screenshots/01-dashboard.png) | ![Log management](docs/screenshots/02-log-management.png) |

| Anomaly detection | Incident management |
|---|---|
| ![Anomaly detection](docs/screenshots/03-anomaly-detection.png) | ![Incident management](docs/screenshots/04-incident-management.png) |

| Root-cause evidence | Reports |
|---|---|
| ![Root-cause evidence](docs/screenshots/05-root-cause-evidence.png) | ![Reports](docs/screenshots/06-reports.png) |

**Screenshot checklist**
- Capture the actual deployed UI at a consistent browser width.
- Use synthetic/sample logs and remove personal information.
- Do not include API keys, tokens, database URLs, email addresses, or other secrets.
- If a screenshot contains illustrative/sample metrics, label them as sample data.
- Do not add an AI Investigation success screenshot until the live Gemini call works.

---

## Problem

When an application fails, engineers often need to inspect large volumes of logs, identify unusual patterns, determine affected services, establish incident severity, and collect evidence for a root-cause investigation. Doing this manually across separate tools can slow down incident triage.

IntelliOps AI provides a workflow for processing logs, surfacing anomalous activity, organizing incidents, and presenting supporting evidence for human review.

## Key capabilities

| Area | Implementation |
|---|---|
| Log ingestion | Upload and validate application log files |
| Log parsing | Parse supported log formats and extract structured events |
| Template extraction | Group recurring log messages into templates |
| Anomaly detection | Isolation Forest, Local Outlier Factor, and statistical baseline fallback |
| Incident grouping | Group anomalous activity into incidents |
| Severity classification | Explainable P1–P4 severity classification |
| Root-cause evidence | Surface earliest failing services, new error patterns, and changes in error activity |
| Similar incident retrieval | Retrieve related historical incidents |
| Runbook/document retrieval | Ingest supported documents and retrieve relevant passages |
| Incident lifecycle | Track incidents from open through investigation, mitigation, and resolution |
| Reporting | Export incident reports in PDF, CSV, and JSON |
| Authentication | JWT-based authentication and per-user resource isolation |
| Optional AI investigation | Gemini-backed structured suggestions; currently unavailable in the deployed environment |

> Root-cause output is evidence for investigation, not proof of causation. AI-generated suggestions must be reviewed by a human and are not automatically executed.

## Production workflow

1. A user signs in and uploads an application log file.
2. The backend validates and parses the file.
3. Log messages are normalized and grouped into templates.
4. Events are aggregated into features over time windows.
5. The anomaly detection pipeline identifies unusual windows.
6. The application groups relevant activity into incidents and assigns severity.
7. Root-cause evidence highlights relevant services, timestamps, and error patterns.
8. Engineers review the evidence, update incident status, and add investigation notes.
9. Reports can be exported for documentation and follow-up.

## Architecture

```mermaid
flowchart TD
    U[User] --> FE[React + TypeScript frontend]
    FE -->|REST API + JWT| API[FastAPI backend]
    API --> AUTH[Authentication and authorization]
    AUTH --> INGEST[Log ingestion and validation]
    INGEST --> PARSE[Log parsing and template extraction]
    PARSE --> FEATURES[Feature engineering]
    FEATURES --> ML[Anomaly detection]
    ML --> INC[Incident grouping and severity]
    INC --> RCA[Root-cause evidence]
    INC --> SIM[Similar incident retrieval]
    AUTH --> DOCS[Document ingestion and retrieval]
    RCA --> REVIEW[Human investigation and review]
    DOCS --> REVIEW
    INC --> REPORTS[PDF / CSV / JSON reports]
    API --> DB[(PostgreSQL)]
    INC --> DB
    DOCS --> DB
    RCA -. Optional provider integration .-> GEMINI[Google Gemini API]
```

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS, Recharts |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy |
| Database | PostgreSQL, Alembic |
| Data processing | NumPy, pandas |
| Machine learning | scikit-learn |
| Log processing | Drain3, regular expressions |
| Retrieval | Sentence Transformers, FAISS, NumPy |
| Generative AI | Google Gemini API (optional; live production call currently unavailable) |
| Authentication | JWT, bcrypt |
| Testing | pytest, HTTPX, Vitest, React Testing Library, Playwright |
| Deployment | Docker, Render, Neon PostgreSQL |
| Version control / CI | Git, GitHub, GitHub Actions |

## Verification and known limitations

### Latest recorded verification

- Backend test suite: **275 passed, 1 warning** (2 December 2026, local run).
- Frontend test and end-to-end counts previously documented in the repository should be treated as historical until rerun against the current commit.
- Production log upload, processing, anomaly detection, incident creation, incident detail, and root-cause evidence were exercised in the deployed application.
- Live Gemini investigation was attempted but returned a Google API `400 FAILED_PRECONDITION` location restriction; it is not currently a verified working production feature.

### Known limitations

- Live Gemini API investigation is unavailable in the current Render deployment region/network route.
- Synthetic model evaluation does not establish real-world anomaly detection accuracy.
- Evaluation against LogHub/HDFS remains outstanding.
- Background jobs and rate limiting have deployment-scope limitations documented in the repository.
- An independent security audit has not been completed.

The platform should be presented as a portfolio/demo application, not as a production-ready enterprise incident response system.

---

## Run locally

### Prerequisites

- Python 3.11 or newer (project development used Python 3.12)
- Node.js and npm
- PostgreSQL
- Git
- Docker (optional)

### 1. Clone the repository

```bash
git clone https://github.com/manishyadav-aiml/IntelliOps-AI.git
cd IntelliOps-AI
```

### 2. Configure and start the backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

Configure the required backend environment variables in `backend/.env`, including a PostgreSQL connection string and a sufficiently strong JWT secret. Keep secrets out of Git.

Run migrations and start the API:

```powershell
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

Backend: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### 3. Configure and start the frontend

Open a second terminal:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
```

Set the local API base URL in `frontend/.env`:

```dotenv
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

Start Vite:

```powershell
npm run dev
```

Frontend: `http://localhost:5173`

### 4. Optional Docker Compose setup

From the repository root, configure the environment required by the compose file and run:

```bash
docker compose up --build
```

### 5. Optional Gemini configuration

The Gemini API key belongs only in the backend environment:

```dotenv
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_supported_model_id
```

Never put the key in frontend variables, commit it, or share it in screenshots. Provider availability depends on Google's supported locations and the network location from which the backend makes the request.

### 6. Sample data

The repository includes sample log and document data under `data/`. Use these files to exercise the ingestion and analysis workflow.

### 7. Diagnostics and tests

From the repository root:

```powershell
python scripts/doctor.py
python scripts/smoke_test.py http://localhost:8000
```

Backend tests:

```powershell
cd backend
pytest -q
```

Frontend checks:

```powershell
cd frontend
npm run lint
npm test
npm run build
npm run e2e
```

---

## Repository structure

```text
IntelliOps-AI/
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
├── frontend/
│   ├── src/
│   ├── tests/
│   └── e2e/
├── data/
│   ├── sample_logs/
│   └── sample_documents/
├── docs/
│   └── screenshots/
├── experiments/
├── scripts/
├── docker-compose.yml
├── render.yaml
└── README.md
```

## Further documentation

See the `docs/` directory for architecture, API, database, ML methodology, RAG, testing, security, and known-limitations documentation.

## Author

**Manish Kumar Yadav**
Final-Year B.Tech — Computer Science Engineering (AI & ML)

- GitHub: [@manishyadav-aiml](https://github.com/manishyadav-aiml)
- Project: [IntelliOps AI](https://github.com/manishyadav-aiml/IntelliOps-AI)

## License

MIT — see [LICENSE](LICENSE).
