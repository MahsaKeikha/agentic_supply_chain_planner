from AGENTS.demand_agent import run as a1
from AGENTS.sourcing_agent import run as a2
from AGENTS.inventory_agent import run as a3
from AGENTS.logistics_agent import run as a4
from AGENTS.resilience_agent import run as a5
def orchestrate(c): return [a(c) for a in (a1,a2,a3,a4,a5)]