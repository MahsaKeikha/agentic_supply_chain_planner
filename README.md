# F115 | Agentic Supply Chain Planner | L3 Gold Standard | v1.0

A governed multi-agent reference system for supply-chain planning, including demand analysis, sourcing, inventory, logistics, resilience, and qualified human review.

## Five-agent architecture

- Demand Agent
- Sourcing Agent
- Inventory Agent
- Logistics Agent
- Resilience Agent

## Gold-standard supply-chain governance

F115 is fail closed. Release requires reviewed demand, suppliers, inventory, logistics, quality and compliance dependencies, resilience, evidence provenance, and explicit qualified-human approval.

Release is blocked for unbounded demand uncertainty, supplier qualification gaps, inventory inaccuracies, lead-time conflicts, active quality or compliance holds, unresolved single-source resilience risks, unreviewed sourcing changes, or incomplete evidence provenance.

The reference system cannot autonomously place orders, commit suppliers, release inventory, reroute shipments, approve suppliers, or override quality holds. Final commercial and operational commitments remain with authorized personnel.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out supply-chain governance suite.
