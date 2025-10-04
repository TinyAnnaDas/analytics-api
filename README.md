# 📊 Analytics API Microservice with FastAPI & TimescaleDB

An open-source analytics API microservice designed to ingest, store, and aggregate large volumes of time-series data (e.g., web traffic events, IoT signals, telemetry). Built on a modern, production-ready stack, it is fully containerized and deployable to the cloud.

This project gives you full control over your data — ingest events via the API, then run powerful time-based aggregations and queries from anywhere (e.g., Jupyter Notebooks, dashboards, or downstream services).

## ✨ Features

- 🚀 **High-Performance API** – Built with FastAPI for speed and developer productivity
- ⏱ **Optimized Time-Series Database** – TimescaleDB (PostgreSQL extension) for high-volume ingestion and efficient queries
- ✅ **Data Validation** – Pydantic + SQLModel for strong schema guarantees
- 📦 **Containerized** – Docker + Docker Compose for easy local development and production parity
- 🔒 **Private Networking** – Optional configuration to restrict DB access to authorized services
- ☁️ **Cloud-Ready** – Pre-configured for Railway + Timescale Cloud deployment
- 📑 **Developer-Friendly** – Jupyter Notebook examples for testing and exploration

## 🛠 Technology Stack

### Backend
- Python 3.12+
- FastAPI
- SQLModel (built on Pydantic + SQLAlchemy)
- TimescaleDB Python integration package
- Uvicorn / Gunicorn

### Database
- PostgreSQL + TimescaleDB extension

### Dev & Deployment
- **uv** – for dependency and virtual environment management
- Docker & Docker Compose
- Railway (for app deployment)
- Jupyter Notebooks (for testing API endpoints)

## ⚙️ Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/analytics-api.git
cd analytics-api
```

### 2. Environment setup with uv (recommended)
```bash
uv venv
source .venv/bin/activate   # Linux/Mac
# .venv\Scripts\activate    # Windows

uv pip install -r requirements.txt
```

### 3. Running with Docker Compose (recommended)
```bash
docker compose up --build --watch
```

- API available at: http://localhost:8002
- Health check: http://localhost:8002/healthz

### 4. Running locally (without Docker for app)

Start TimescaleDB in Docker:
```bash
docker compose up db
```

Create `.env` with your DB connection string:
```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/analytics
```

Run FastAPI app directly:
```bash
uvicorn app.main:app --reload --port 8000
```

## 🔗 API Endpoints

### Health
- `GET /healthz` – Service health check

### Events
- `POST /api/events/` – Ingest event data (JSON schema: EventCreateSchema)
- `GET /api/events/` – Query aggregated events

**Query params:**
- `duration` (e.g. "1 hour", "1 day")
- `page` (pagination)

## 🚀 Deployment

- **Timescale Cloud** → Managed production TimescaleDB instance
- **Railway** → One-click container deployment

**Files included:**
- `railway.json` → Railway service config
- `Dockerfile.web` → Optimized FastAPI image

## 📚 Example Workflow

1. Spin up services with Docker

2. Send event data from a Jupyter Notebook:
```python
import requests

payload = {"event_type": "page_view", "user_id": "123", "timestamp": "2025-10-02T12:00:00Z"}
res = requests.post("http://localhost:8002/api/events/", json=payload)
print(res.json())
```

3. Query aggregates (e.g. events over last hour):
```python
res = requests.get("http://localhost:8002/api/events/?duration=1 hour")
print(res.json())
```

## 📝 License

This project is open-source and available under the MIT License.

## Docker
- `docker build -t analytics-api -f Dockerfile.web .`
- `docker run analytics-api`

becomes

- `docker compose up --watch`
- `docker compose down` or `docker compose -v` (to remove volumes)
- `docker compose run app /bin/bash` or `docker compose run app python`