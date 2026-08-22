from AGENTS.demand_agent import run as demand
from AGENTS.sourcing_agent import run as sourcing
from AGENTS.inventory_agent import run as inventory
from AGENTS.logistics_agent import run as logistics
from AGENTS.resilience_agent import run as resilience
from safety.policy import authorize


def orchestrate(context: dict) -> dict:
    """Run supply-chain specialists and apply fail-closed governance."""
    results = [
        demand(context),
        sourcing(context),
        inventory(context),
        logistics(context),
        resilience(context),
    ]
    governance = authorize("supply_chain_recommendation_release", context)
    return {
        "system": "F115",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_review_required": True,
        "autonomous_order_authority": False,
        "autonomous_supplier_commitment_authority": False,
    }
