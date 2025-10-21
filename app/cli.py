from __future__ import annotations
import argparse
import json
from pathlib import Path

from .repository import PolicyRepository
from .service import PolicyService
from .models import PolicyQuery


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch patient insurance policies (demo)")
    parser.add_argument("patient_id", help="Patient identifier, e.g., patient-001")
    parser.add_argument("--all", action="store_true", help="Include inactive policies")
    parser.add_argument("--data-dir", default=str(Path(__file__).resolve().parent / "data"))
    args = parser.parse_args()

    repo = PolicyRepository(args.data_dir)
    service = PolicyService(repo)

    policies = service.fetch_policies(PolicyQuery(patient_id=args.patient_id, active_only=not args.all))
    print(json.dumps([p.model_dump() for p in policies], indent=2, default=str))


if __name__ == "__main__":
    main()
