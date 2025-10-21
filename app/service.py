from __future__ import annotations
from typing import List, Optional

from .models import PolicyDetails, PolicyQuery
from .repository import PolicyRepository


class PolicyService:
    def __init__(self, repository: PolicyRepository) -> None:
        self.repository = repository

    def fetch_policies(self, query: PolicyQuery) -> List[PolicyDetails]:
        return self.repository.list_patient_policies(query.patient_id, query.active_only)

    def fetch_policy(self, patient_id: str, policy_id: str) -> Optional[PolicyDetails]:
        return self.repository.get_patient_policy(patient_id, policy_id)
