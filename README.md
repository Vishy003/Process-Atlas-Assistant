# Process Atlas Assistant

Internal engineering knowledge assistant project for organizing process notes, SOPs, and experiment logs into queryable context for LLM workflows.

## What a reviewer should understand first

Process Atlas helps an engineering team answer “what happened and what should we do next?” by collecting incident notes, runbooks, and experiment logs into one searchable handoff.

- **Who uses it:** software engineers, SREs, release managers, or interns preparing an incident or deployment handoff.
- **Problem it solves:** important engineering context often lives in scattered notes, so people waste time rebuilding the story during incidents and reviews.
- **What to try in the browser:** choose a sample case, click **Load Case Pack**, then **Generate Handoff Context** to see ranked evidence and an assistant-ready summary.
- **What makes it SWE-level:** FastAPI endpoints, JSON-backed persistence, retrieval ranking, sample case packs, and end-to-end tests.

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
