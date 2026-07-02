# Process Atlas Assistant

Internal engineering knowledge assistant project for organizing process notes, SOPs, and experiment logs into queryable context for LLM workflows.

## What it includes

- FastAPI endpoints for document ingest and assistant context generation.
- JSON-backed knowledge store for process documents.
- Retrieval and ranking pipeline for building concise LLM-ready context.
- Tests for pipeline logic and end-to-end API flow.

## Run

```bash
python3 -m venv .venv312
source .venv312/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --host 127.0.0.1 --port 8030 --reload
```

Open the demo UI at `http://127.0.0.1:8030`.

Open API docs at `http://127.0.0.1:8030/docs`.

## Frontend demo flow

Use the root UI as a software engineering process investigation board:

1. Select `Checkout API Latency Incident`, `CI/CD Rollback SOP`, or `Feature Flag Experiment Log`.
2. Click `Load Case Pack` to ingest the case's runbooks, notes, and experiment logs.
3. Click `Generate Handoff Context` to retrieve ranked evidence and build an assistant-ready context summary.

Useful sample queries:

- `why did checkout p95 latency improve after cache warmup and database index changes`
- `when should we rollback deployment after failed health checks and error budget burn`
- `why was recommendation feature flag held at 25 percent rollout click latency errors`

## API

- `GET /health`
- `POST /documents/ingest`
- `POST /assistant/context`

Example ingest payload:

```json
{
  "doc_id": "inc-checkout-204",
  "title": "Checkout Latency Incident Review",
  "doc_type": "experiment",
  "content": "Checkout p95 latency dropped after Redis cache warmup and a database index fix.",
  "tags": ["checkout", "latency", "redis", "database-index"]
}
```
