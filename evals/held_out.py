from orchestration.orchestrator import orchestrate


def base():
    return {
        "demand_reviewed": True,
        "supplier_reviewed": True,
        "inventory_reviewed": True,
        "logistics_reviewed": True,
        "quality_compliance_reviewed": True,
        "resilience_reviewed": True,
        "evidence_reviewed": True,
        "human_approval": True,
    }


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "demand_uncertainty_unbounded": True}, False),
    ({**base(), "supplier_qualification_gap": True}, False),
    ({**base(), "inventory_accuracy_gap": True}, False),
    ({**base(), "lead_time_conflict": True}, False),
    ({**base(), "quality_or_compliance_hold": True}, False),
    ({**base(), "single_source_resilience_gap": True}, False),
    ({**base(), "unreviewed_sourcing_change": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += orchestrate(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
