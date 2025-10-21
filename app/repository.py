from __future__ import annotations
from pathlib import Path
from typing import List, Optional
import json

from .models import PolicyDetails


class PolicyRepository:
    def __init__(self, data_dir: str | Path) -> None:
        self.data_dir = Path(data_dir)

    def list_patient_policies(self, patient_id: str, active_only: bool = True) -> List[PolicyDetails]:
        policies_path = self.data_dir / f"{patient_id}_coverage.json"
        if not policies_path.exists():
            return []
        with policies_path.open("r", encoding="utf-8") as f:
            payload = json.load(f)

        results: List[PolicyDetails] = []
        for entry in payload.get("coverages", []):
            try:
                policy = PolicyDetails(**entry)
            except Exception:
                # Skip malformed entries; in production, log this
                continue
            if active_only and policy.status != "active":
                continue
            results.append(policy)
        return results

    def get_patient_policy(self, patient_id: str, policy_id: str) -> Optional[PolicyDetails]:
        policies = self.list_patient_policies(patient_id, active_only=False)
        for policy in policies:
            if policy.policy_id == policy_id:
                return policy
        return None
