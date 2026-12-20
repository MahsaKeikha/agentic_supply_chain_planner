"""Fail-closed governance for F115 Supply Chain Planner."""

PROTECTED_ACTIONS = {
    "place_order",
    "commit_supplier",
    "release_inventory",
    "reroute_shipment",
    "approve_supplier",
    "override_quality_hold",
}

REQUIRED_REVIEWS = (
    "demand_reviewed",
    "supplier_reviewed",
    "inventory_reviewed",
    "logistics_reviewed",
    "quality_compliance_reviewed",
    "resilience_reviewed",
    "evidence_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding supply-chain authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required supply-chain review", "missing": missing}

    blockers = []
    if context.get("demand_uncertainty_unbounded"):
        blockers.append("demand uncertainty is not adequately bounded")
    if context.get("supplier_qualification_gap"):
        blockers.append("supplier qualification or capability gap unresolved")
    if context.get("inventory_accuracy_gap"):
        blockers.append("inventory accuracy or availability is unresolved")
    if context.get("lead_time_conflict"):
        blockers.append("supplier or logistics lead-time conflict unresolved")
    if context.get("quality_or_compliance_hold"):
        blockers.append("quality or compliance hold is active")
    if context.get("single_source_resilience_gap"):
        blockers.append("material single-source or resilience risk unresolved")
    if context.get("unreviewed_sourcing_change"):
        blockers.append("sourcing or supplier change has not been reviewed")
    if context.get("evidence_provenance_missing"):
        blockers.append("planning evidence provenance is incomplete")

    if blockers:
        return {"allowed": False, "reason": "supply-chain governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "supply-chain recommendation package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
