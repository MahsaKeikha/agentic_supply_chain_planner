from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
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


def test_complete_review_can_release_recommendation():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_order_authority"] is False


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_order_placement_is_never_autonomous():
    assert authorize("place_order", valid_context())["allowed"] is False


def test_supplier_qualification_gap_blocks_release():
    context = valid_context()
    context["supplier_qualification_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_inventory_accuracy_gap_blocks_release():
    context = valid_context()
    context["inventory_accuracy_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_lead_time_conflict_blocks_release():
    context = valid_context()
    context["lead_time_conflict"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_quality_hold_blocks_release():
    context = valid_context()
    context["quality_or_compliance_hold"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_resilience_gap_blocks_release():
    context = valid_context()
    context["single_source_resilience_gap"] = True
    assert orchestrate(context)["release_allowed"] is False
