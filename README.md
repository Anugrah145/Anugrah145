# Patient Insurance Policy API (Demo)

A small FastAPI demo that fetches a patient's medical insurance policy details from synthetic FHIR-like coverage data.

## Quickstart

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the API:

```bash
uvicorn app.main:app --reload --port 8000
```

3. Try the endpoints:

- Health: `GET http://localhost:8000/healthz`
- List policies: `POST http://localhost:8000/policies`

Example body:

```json
{ "patient_id": "patient-001", "active_only": true }
```

- Get policy by id:

`GET http://localhost:8000/patients/patient-001/policies/cov-001`

4. CLI demo:

```bash
python -m app.cli patient-001
python -m app.cli patient-001 --all
```

## Data

Synthetic example data is under `app/data/` and models a simplified view of FHIR `Coverage` with mapped fields (payer, subscriber, period, product type, benefits, and cost shares). These are realistic, non-PHI samples for demonstration.
