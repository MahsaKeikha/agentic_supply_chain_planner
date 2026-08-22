from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "demand_reviewed": True,
    "supplier_reviewed": True,
    "inventory_reviewed": True,
    "logistics_reviewed": True,
    "quality_compliance_reviewed": True,
    "resilience_reviewed": True,
    "evidence_reviewed": True,
    "human_approval": True,
}

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
