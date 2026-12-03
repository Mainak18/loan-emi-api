# Loan EMI Calculator API

A small FastAPI service that calculates the monthly EMI for a reducing-balance loan.
It exists to demonstrate a complete GitLab CI/CD pipeline with built-in security scanning.

## Pipeline

| Stage | Job | What it does |
|---|---|---|
| test | `unit-tests` | Installs dependencies and runs pytest; results appear in the pipeline's Tests tab |
| test | `semgrep-sast` | GitLab SAST scans the Python code for common security issues |
| test | `secret_detection` | Scans commits for leaked keys, tokens and passwords |
| build | `build-image` | Builds a Docker image (non-root user) and pushes it to the project's Container Registry (default branch only) |

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs and try:

```
GET /emi?principal=100000&annual_rate=12&months=12
```

## Run with Docker

```bash
docker build -t emi-api .
docker run -p 8000:8000 emi-api
```
