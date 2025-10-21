from __future__ import annotations
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from .models import PolicyQuery
from .repository import PolicyRepository
from .service import PolicyService

DATA_DIR = Path(__file__).resolve().parent / "data"

app = FastAPI(title="Patient Insurance Policy API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

repo = PolicyRepository(DATA_DIR)
service = PolicyService(repo)


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.post("/policies")
def list_policies(query: PolicyQuery):
    return service.fetch_policies(query)


@app.get("/patients/{patient_id}/policies/{policy_id}")
def get_policy(patient_id: str, policy_id: str):
    policy = service.fetch_policy(patient_id, policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy
