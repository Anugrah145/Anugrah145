from __future__ import annotations
from datetime import date
from typing import List, Optional
from pydantic import BaseModel, Field


class PolicyPayer(BaseModel):
    id: str
    name: str
    plan_id: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None


class PolicySubscriber(BaseModel):
    id: str
    relationship: str = Field(description="Relationship of subscriber to the patient e.g., self, spouse, child")
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    member_id: Optional[str] = None
    group_number: Optional[str] = None


class PolicyCoveragePeriod(BaseModel):
    start: Optional[date] = None
    end: Optional[date] = None


class PolicyCostShare(BaseModel):
    type: str = Field(description="copay | coinsurance | deductible | out-of-pocket")
    network: Optional[str] = Field(default=None, description="in-network | out-of-network")
    amount: Optional[float] = None
    currency: Optional[str] = "USD"
    notes: Optional[str] = None


class PolicyBenefit(BaseModel):
    category: str = Field(description="e.g., medical, dental, vision, pharmacy")
    cost_shares: List[PolicyCostShare] = Field(default_factory=list)


class PolicyDetails(BaseModel):
    policy_id: str
    status: str = Field(description="active | cancelled | draft | entered-in-error")
    patient_id: str
    payer: PolicyPayer
    subscriber: PolicySubscriber
    coverage_period: PolicyCoveragePeriod
    plan_name: Optional[str] = None
    network: Optional[str] = None
    product_type: Optional[str] = Field(default=None, description="HMO | PPO | EPO | POS | HDHP")
    class_of_coverage: Optional[str] = Field(default=None, description="commercial | medicare | medicaid | self-pay | other")
    benefits: List[PolicyBenefit] = Field(default_factory=list)
    identifiers: List[str] = Field(default_factory=list)
    raw_source: Optional[dict] = Field(default=None, description="Original source payload, e.g., FHIR Coverage resource")


class PolicyQuery(BaseModel):
    patient_id: str
    active_only: bool = True
