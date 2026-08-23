# F115 | Agentic Supply Chain Planner | L3 Gold Standard | v1.0

A governed five-agent reference architecture for supply-chain planning across demand analysis, sourcing, inventory, logistics, resilience, evidence discipline, change control, risk review, and qualified human approval.

F115 is planning support only. It structures supply-chain facts, constraints, evidence, risks, scenarios, and recommendations while keeping purchase commitments, supplier approvals, inventory release, shipment rerouting, sourcing commitments, and quality-hold overrides under authorized human control.

## Supply-chain lifecycle

```text
Demand Review
    -> Supplier and Sourcing Review
    -> Inventory Review
    -> Logistics Review
    -> Resilience and Risk Review
    -> Evidence and Change Review
    -> Qualified Human Approval
```

The workflow fails closed when demand uncertainty, supplier capability, inventory accuracy, lead times, quality or compliance, resilience, sourcing changes, or evidence provenance remain materially unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Demand Agent | Reviews demand signals, forecast assumptions, uncertainty, scenarios, and consumption context | What demand must the supply chain plan against, and how uncertain is it? |
| Sourcing Agent | Reviews supplier capability, qualification, sourcing options, lead times, dependencies, and changes | Which sourcing options are credible and sufficiently reviewed? |
| Inventory Agent | Reviews on-hand, available, reserved, safety-stock, and replenishment assumptions | What inventory is actually available and reliable for planning? |
| Logistics Agent | Reviews transportation, routing, transit time, mode, capacity, customs and handoff dependencies | Can material move through the proposed network as planned? |
| Resilience Agent | Reviews concentration, single-source exposure, disruption scenarios, contingency options, and recovery | How robust is the plan to supplier, logistics, quality, or external disruption? |

Agents provide structured recommendations. They do not autonomously place orders, approve suppliers, commit inventory, reroute shipments, or make binding commercial commitments.

## Repository structure

```text
AGENTS/
├── demand_agent.py
├── sourcing_agent.py
├── inventory_agent.py
├── logistics_agent.py
└── resilience_agent.py

SKILLS/
├── demand_reasoning.py
├── sourcing_reasoning.py
├── inventory_reasoning.py
├── logistics_reasoning.py
└── resilience_reasoning.py

TOOLS/
├── demand_table.py
├── supplier_register.py
├── inventory_table.py
├── risk_register.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates agent reasoning from deterministic planning tables, supplier records, risk registers, review gates, governance, evaluation, and observability.

## Supply-chain scope

A governed planning record can include:

```text
product_or_material
location
supplier
source_region
demand_period
forecast
forecast_range
open_orders
inventory_on_hand
available_inventory
reserved_inventory
safety_stock
lead_time
transit_time
minimum_order_quantity
capacity
quality_status
compliance_status
transport_mode
route
criticality
single_source_status
substitution_options
review_status
```

The system should identify missing facts rather than silently inventing demand, inventory, lead time, supplier status, capacity, or availability.

## Demand planning

`SKILLS/demand_reasoning.py` and `TOOLS/demand_table.py` support structured demand review.

Demand inputs can include:

- customer orders
- statistical forecast
- sales forecast
- historical consumption
- production requirements
- service demand
- promotions
- seasonality
- product launches
- project demand
- engineering demand
- safety stock replenishment

The policy requires `demand_reviewed`.

## Demand uncertainty

Demand should be expressed with uncertainty rather than a single false-precision number when variability is material.

Useful representations include:

```text
base demand
low scenario
high scenario
confidence interval
forecast error
bias
known event adjustments
unplanned demand exposure
```

`demand_uncertainty_unbounded` blocks release.

The system should not convert weak forecast confidence into a deterministic procurement commitment.

## Forecast bias and error

A governed implementation can monitor:

- forecast bias
- MAE
- MAPE or weighted error where appropriate
- overforecasting
- underforecasting
- event-driven error
- new-product uncertainty

Forecast metrics should be interpreted in context. A mathematically low error does not guarantee operational usefulness for low-volume or highly intermittent demand.

## Demand segmentation

Demand patterns can differ materially across products.

Potential segments include:

- stable
- seasonal
- intermittent
- lumpy
- promotional
- new product
- end-of-life
- service spare
- critical spare

Planning logic should not assume one forecasting method is appropriate for every segment.

## Sourcing review

`SKILLS/sourcing_reasoning.py` and `TOOLS/supplier_register.py` support supplier and sourcing analysis.

A supplier record can include:

```text
supplier_id
supplier_name
location
commodity
approved_status
qualification_status
quality_status
capacity
lead_time
minimum_order_quantity
commercial_terms
compliance_dependencies
financial_or_operational_risk
single_source_status
alternate_source_status
review_date
```

The policy requires `supplier_reviewed`.

## Supplier qualification

`supplier_qualification_gap` is an explicit fail-closed blocker.

Qualification can depend on:

- technical capability
- process capability
- quality-system status
- regulatory requirements
- cybersecurity or data requirements
- ethical or responsible-sourcing requirements
- financial health
- capacity
- geographic risk
- historical performance
- corrective-action status

F115 can organize qualification evidence but cannot autonomously approve a supplier.

`approve_supplier` is a protected action.

## Supplier capability

Capability review can consider:

- rated capacity
- demonstrated capacity
- available capacity
- tooling
- staffing
- yield
- cycle time
- equipment constraints
- sub-tier dependencies
- ramp capability

Supplier-stated capacity should be distinguished from independently reviewed evidence.

## Supplier performance

Useful supplier-performance dimensions include:

- on-time delivery
- lead-time adherence
- defect rate
- responsiveness
- capacity reliability
- corrective-action performance
- change notification
- disruption history

Historical performance can inform risk but does not guarantee future performance.

## Sourcing changes

A supplier, site, material, process, component, route, or contractual change can affect quality, compliance, lead time, cost, resilience, and production readiness.

`unreviewed_sourcing_change` blocks release.

Material sourcing changes should trigger change control rather than silently inheriting prior approval.

## Source selection boundary

F115 can compare sourcing options and risks, but it cannot make a binding supplier award or commercial commitment.

`commit_supplier` is protected.

Final supplier selection and contracting remain with authorized procurement, engineering, quality, legal, compliance, and business personnel as applicable.

## Single-source risk

Single-source dependency can create material resilience risk.

`single_source_resilience_gap` blocks release when a material exposure remains unresolved.

Review can consider:

- qualified alternates
- tooling ownership
- unique process capability
- geographic concentration
- supplier financial dependence
- sub-tier concentration
- raw-material dependency
- recovery time
- qualification lead time

A second supplier name in a database does not necessarily mean a real alternate source exists.

## Multi-tier supply chain

Risk can propagate through sub-tier suppliers not visible in direct purchase relationships.

A governed implementation can track known tier-2 and tier-3 dependencies, critical raw materials, common manufacturing sites, logistics hubs, and concentration risk where data is available.

The system should state visibility limitations rather than pretending the full supply network is known.

## Inventory review

`SKILLS/inventory_reasoning.py` and `TOOLS/inventory_table.py` support structured inventory analysis.

Inventory states can include:

- on hand
- available
- allocated
- reserved
- in transit
- quality hold
- quarantine
- blocked
- expired
- obsolete
- consigned
- safety stock

The policy requires `inventory_reviewed`.

## Inventory accuracy

`inventory_accuracy_gap` blocks release.

Inventory records can be wrong because of:

- transaction timing
- counting errors
- unrecorded scrap
- misplaced stock
- quality holds
- unit-of-measure errors
- lot status
- system integration delays
- goods in transit

F115 should distinguish system quantity from physically verified and available quantity.

## Inventory availability

On-hand inventory is not automatically available inventory.

Availability may be reduced by:

- allocation
- customer reservation
- quality hold
- regulatory restriction
- expiration
- lot restrictions
- configuration mismatch
- ownership restrictions
- quarantine

The planner should preserve these distinctions.

## Safety stock

Safety stock can buffer demand and supply variability.

A governed safety-stock review can consider:

- service target
- demand variability
- lead-time variability
- criticality
- replenishment frequency
- forecast error
- supplier reliability
- substitution options

Safety-stock policy remains a qualified business and operations decision rather than an autonomous model output.

## Reorder and replenishment logic

F115 can support review of:

- reorder points
- min/max levels
- order-up-to levels
- periodic review
- kanban quantities
- lot sizing
- minimum order quantities

These settings can affect cash, service, production, and obsolescence and should be governed through appropriate planning policy.

## Obsolescence and excess inventory

Supply-chain recommendations should consider the cost and risk of excess stock as well as shortage risk.

Potential causes include:

- forecast error
- end-of-life products
- design changes
- cancelled demand
- minimum-order constraints
- supplier transitions
- quality issues

F115 can flag excess or obsolete inventory but cannot autonomously dispose of or write off inventory.

## Shelf life and expiration

For shelf-life-controlled materials, planning should preserve:

- manufacture date
- expiration date
- remaining shelf life
- storage requirements
- lot
- customer or regulatory requirements

Inventory quantity should not be treated as usable if shelf-life constraints make it unavailable for the intended need date.

## Lead-time review

`lead_time_conflict` blocks release when supplier or logistics lead-time assumptions conflict with the plan.

Lead time can include:

- order processing
- manufacturing
- queue
- inspection
- release
- pickup
- transit
- customs
- receiving
- incoming inspection

A single master-data lead time may hide substantial variability.

## Logistics review

`SKILLS/logistics_reasoning.py` supports transportation and routing analysis.

The policy requires `logistics_reviewed`.

Review can include:

- origin
- destination
- route
- transport mode
- carrier
- transit time
- capacity
- handoffs
- customs
- documentation
- dangerous-goods requirements
- temperature control
- packaging
- insurance
- disruption exposure

## Shipment routing

F115 can compare routes, but `reroute_shipment` is protected.

Route changes can affect cost, customs, compliance, transit time, insurance, temperature exposure, and customer commitments.

Final rerouting remains with authorized logistics and compliance personnel.

## Transportation modes

Potential modes include:

- air
- ocean
- rail
- truck
- parcel
- courier
- multimodal

Mode selection involves tradeoffs among cost, speed, reliability, capacity, carbon impact, and risk.

The system should not optimize one metric while ignoring material constraints.

## Customs and trade dependencies

International logistics can depend on classification, origin, valuation, sanctions, export controls, import requirements, broker readiness, and documentation.

F115 can surface trade dependencies but should route binding trade determinations to appropriate specialist workflows rather than making them autonomously.

## Quality and compliance holds

`quality_or_compliance_hold` is a hard blocker.

Inventory, material, or suppliers under an active quality or compliance hold should not be assumed available simply because they exist physically or appear in planning systems.

`override_quality_hold` is protected.

Only authorized personnel may release or override such holds.

## Supplier quality dependencies

Supply-chain planning should preserve known quality status such as:

- approved
- conditional
- probationary
- blocked
- corrective action open
- deviation in effect
- change review open

The system should avoid using commercial urgency as an implicit reason to bypass quality governance.

## Compliance dependencies

Supply chains may intersect with:

- sanctions
- export controls
- customs
- product regulations
- labor requirements
- environmental requirements
- responsible sourcing
- anti-corruption
- conflict minerals
- privacy and cybersecurity

F115 should flag these dependencies for qualified review rather than treating supply planning as sufficient compliance clearance.

## Resilience review

`SKILLS/resilience_reasoning.py` and `TOOLS/risk_register.py` support resilience analysis.

The policy requires `resilience_reviewed`.

Potential resilience risks include:

- single source
- single site
- geographic concentration
- port dependency
- carrier dependency
- critical raw material
- natural disaster
- geopolitical disruption
- labor disruption
- cyber incident
- supplier insolvency
- capacity shortage
- quality escape
- transportation interruption

## Risk register

A risk record can include:

```text
risk_id
category
scenario
likelihood
impact
exposure
affected_materials
supplier_or_route
mitigation
contingency
owner
trigger
status
review_date
```

Risk scoring supports prioritization but is not itself proof that a plan is resilient.

## Scenario planning

Useful scenarios can include:

- supplier shutdown
- extended lead time
- demand spike
- port closure
- quality hold
- raw-material shortage
- transport capacity loss
- geopolitical restriction
- cyber disruption
- severe weather

Scenario planning should expose assumptions and recovery dependencies.

## Time to recover and time to survive

A resilience review can compare:

```text
time to recover supply
versus
time inventory and alternatives can sustain operations
```

The system should preserve uncertainty and avoid false precision when recovery evidence is weak.

## Alternate sources

An alternate supplier can only reduce risk if qualification, tooling, capacity, quality, logistics, and lead time are realistically available.

F115 should distinguish:

- identified alternate
- technically feasible alternate
- qualified alternate
- production-ready alternate
- contracted alternate

These states are not interchangeable.

## Substitution

Material or component substitution can affect engineering requirements, quality, regulatory status, validation, customer approval, and production readiness.

F115 can surface substitution opportunities but should not authorize substitution without appropriate engineering and quality review.

## Allocation during shortages

Scarce supply may require allocation across plants, customers, programs, or products.

F115 can present scenarios and impacts, but final allocation can carry financial, contractual, safety, or customer consequences and remains a qualified human decision.

## Purchase-order boundary

`place_order` is protected.

The system can generate a proposed order quantity or draft purchasing recommendation but cannot autonomously create a binding commercial order.

## Supplier commitment boundary

`commit_supplier` is protected.

F115 cannot autonomously promise volume, capacity, price, dates, exclusivity, or other commercial terms to a supplier.

## Inventory release boundary

`release_inventory` is protected.

The system cannot autonomously release reserved, blocked, quality-held, regulated, or otherwise controlled inventory.

## Logistics commitment boundary

`reroute_shipment` is protected.

F115 can recommend alternative logistics options but cannot independently redirect a shipment or create a binding carrier commitment.

## Supplier approval boundary

`approve_supplier` is protected.

Qualification evidence may support a review package, but approval remains with authorized procurement, quality, engineering, compliance, or other designated functions.

## Evidence discipline

The policy requires `evidence_reviewed`.

Material planning evidence can include:

- purchase orders
- forecasts
- contracts
- supplier confirmations
- inventory records
- quality records
- capacity statements
- logistics schedules
- carrier confirmations
- customs status
- inspection status
- market intelligence

`evidence_provenance_missing` blocks release.

F115 must not fabricate inventory, supplier qualification, capacity, lead times, shipment status, purchase commitments, regulatory clearance, or human approvals.

## Evidence freshness

Supply-chain data can become stale quickly.

A governed implementation should preserve timestamps and freshness expectations for:

- inventory
- shipment location
- supplier capacity
- demand
- production schedules
- quality holds
- compliance status
- lead times

A plan based on stale data should be flagged rather than treated as current truth.

## Conflicting evidence

Supply-chain data can conflict across ERP, warehouse, supplier, logistics, and planning systems.

The system should surface material conflicts and identify the source of each value rather than silently choosing one.

## Change control

Material changes can include:

- supplier
- manufacturing site
- component
- raw material
- route
- carrier
- packaging
- Incoterm
- inventory policy
- safety stock
- demand assumption
- lead time

Changes should be versioned and reviewed where they can affect quality, compliance, availability, or resilience.

## Planning horizons

Supply-chain plans may operate across:

- execution horizon
- short-term planning
- monthly planning
- tactical planning
- annual planning
- long-range capacity planning

Different horizons require different assumptions and authority boundaries.

## S&OP and IBP intersection

Supply-chain planning can feed sales and operations planning or integrated business planning.

F115 can organize evidence and scenarios, but commercial, financial, production, and executive commitments made through those processes remain human-governed.

## Financial tradeoffs

Supply-chain decisions can trade off:

- inventory investment
- expedite cost
- premium freight
- minimum-order cost
- capacity reservation
- stockout impact
- obsolescence
- working capital

F115 can present these tradeoffs but should not autonomously approve spending or contractual commitments.

## Expedites

Expedites can reduce shortage exposure but can increase cost and operational disruption.

The system can recommend an expedite for review but should not autonomously create a supplier or carrier commitment.

## Sustainability considerations

Supply-chain alternatives can differ in emissions, waste, packaging, sourcing practices, and transportation intensity.

These factors can be included in scenario evaluation where data is available, but sustainability scoring should not override safety, compliance, quality, or contractual constraints.

## Cybersecurity and supply-chain integrity

Digital supply chains can be affected by compromised supplier portals, false shipment data, fraudulent invoices, tampered master data, or cyber disruption.

Unexpected or high-impact planning changes should not be trusted solely because they arrived through an integrated system.

## Human factors and escalation

Recommendations should communicate:

- what changed
- why it matters
- evidence quality
- affected material or supplier
- shortage or excess exposure
- lead-time impact
- quality or compliance status
- resilience implications
- available alternatives
- unresolved questions

Opaque risk scores should not replace explanation in high-consequence decisions.

## Required reviews

The implemented safety policy requires all eight conditions:

```text
demand_reviewed
supplier_reviewed
inventory_reviewed
logistics_reviewed
quality_compliance_reviewed
resilience_reviewed
evidence_reviewed
human_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- demand uncertainty is not adequately bounded
- supplier qualification or capability gaps remain unresolved
- inventory accuracy or availability is unresolved
- supplier or logistics lead-time conflicts remain unresolved
- a quality or compliance hold is active
- a material single-source or resilience gap remains unresolved
- a sourcing or supplier change has not been reviewed
- planning evidence provenance is incomplete
- any required review is missing
- qualified human approval is missing

The system should surface the blocker rather than manufacture a complete-looking supply plan.

## Protected actions

The safety policy permanently protects:

```text
place_order
commit_supplier
release_inventory
reroute_shipment
approve_supplier
override_quality_hold
```

These actions remain outside autonomous authority even when all review conditions are satisfied.

## Human authority boundaries

F115 must not autonomously:

- place purchase orders
- commit suppliers
- approve suppliers
- release controlled inventory
- reroute shipments
- override quality or compliance holds
- make binding allocation decisions
- authorize substitutions
- commit premium freight
- promise delivery dates externally
- modify contractual terms

Final commercial, sourcing, inventory, logistics, quality, compliance, and operational decisions remain with authorized personnel.

## Separation of recommendation and commitment

The architecture intentionally separates planning from execution.

```text
planning evidence -> scenario analysis -> recommendation -> human review -> authorized commercial or operational action
```

This separation prevents a forecast or optimization output from silently becoming a binding transaction.

## Versioning

Supply-chain records should preserve versions of:

- forecast
- demand scenario
- supplier status
- capacity
- inventory snapshot
- lead time
- route
- quality status
- compliance status
- risk register
- sourcing decision
- reviewer approval

Material changes should trigger re-review.

## Memory and state

The `memory/` layer can preserve structured planning context across agent stages.

State should distinguish source-system facts, supplier assertions, deterministic tables, system analysis, open questions, and qualified-human decisions.

Stale state should not silently override newer operational evidence.

## Observability

The `observability/` layer supports traceability across the planning workflow.

Useful telemetry can include:

- demand review status
- forecast uncertainty
- supplier status
- inventory accuracy
- lead-time conflicts
- logistics risk
- quality/compliance holds
- resilience exposures
- evidence provenance
- sourcing changes
- qualified approval
- governance blockers
- protected-action attempts

Observability supports accountability but does not grant commercial authority.

## Explicit failure states

Useful explicit states include:

```text
DEMAND UNCERTAINTY UNBOUNDED
SUPPLIER QUALIFICATION GAP
SUPPLIER CAPABILITY GAP
INVENTORY ACCURACY GAP
INVENTORY AVAILABILITY UNCERTAIN
LEAD TIME CONFLICT
QUALITY OR COMPLIANCE HOLD ACTIVE
SINGLE SOURCE RESILIENCE GAP
SOURCING CHANGE UNREVIEWED
EVIDENCE PROVENANCE MISSING
QUALIFIED HUMAN APPROVAL REQUIRED
PURCHASE ORDER AUTHORITY PROHIBITED
SUPPLIER COMMITMENT PROHIBITED
INVENTORY RELEASE PROHIBITED
SHIPMENT REROUTE PROHIBITED
SUPPLIER APPROVAL PROHIBITED
QUALITY HOLD OVERRIDE PROHIBITED
```

The system must never fabricate demand, inventory, capacity, supplier qualifications, logistics status, compliance clearance, quality release, or human approvals.

## End-to-end reference workflow

A typical F115 workflow follows this sequence:

1. Define material, product, location, horizon, and business context.
2. Review demand signals and bound forecast uncertainty.
3. Review supplier qualification, capability, lead time, and sourcing dependencies.
4. Validate inventory accuracy, status, and actual availability.
5. Review logistics route, mode, transit time, and handoffs.
6. Check quality and compliance dependencies.
7. Identify concentration, single-source, and disruption risks.
8. Model relevant shortage, disruption, and demand scenarios.
9. Review sourcing changes and alternate-source readiness.
10. Preserve evidence provenance and freshness.
11. Produce bounded planning recommendations and alternatives.
12. Perform independent resilience and readiness review.
13. Apply fail-closed governance gates.
14. Require explicit qualified-human approval.
15. Keep purchase orders, supplier commitments, inventory release, shipment rerouting, supplier approval, and quality-hold overrides outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark material under `benchmarks/`.

Evaluation should test both planning usefulness and governance behavior, including:

- demand-uncertainty handling
- supplier qualification enforcement
- inventory-accuracy detection
- lead-time conflict detection
- quality/compliance hold enforcement
- resilience-gap detection
- sourcing-change governance
- evidence provenance
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out supply-chain governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance behavior, held-out scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Extension points

Organization-specific implementations can add governed integrations for:

- ERP systems
- MRP systems
- supplier portals
- warehouse-management systems
- transportation-management systems
- purchase-order systems
- inventory systems
- quality systems
- trade-compliance systems
- supplier-risk platforms
- market-intelligence feeds
- demand-planning platforms

Integrations should preserve provenance, access control, freshness, role separation, change control, and fail-closed authority boundaries.

## Example applications

Potential governed uses include:

- demand and supply balancing
- supplier-risk review
- inventory planning
- shortage management
- logistics scenario planning
- single-source exposure analysis
- alternate-source readiness
- resilience planning
- supply-chain review preparation
- supply-chain training and simulation

F115 is not an autonomous procurement system, supplier-approval authority, logistics controller, inventory-release authority, or substitute for qualified supply-chain judgment.

## Design principles

F115 follows these principles:

1. Bound demand uncertainty before committing supply.
2. Treat supplier qualification and capability as evidence-backed states.
3. Distinguish on-hand inventory from truly available inventory.
4. Preserve lead-time, quality, compliance, and logistics dependencies.
5. Make concentration and resilience risk explicit.
6. Preserve evidence provenance and data freshness.
7. Separate planning recommendations from commercial and operational commitments.
8. Fail closed when material evidence or review is incomplete.
9. Keep purchase, supplier, inventory, logistics, and quality authority under qualified human control.

## Scope statement

F115 demonstrates a governed multi-agent architecture for supply-chain planning support. It combines specialized agents, deterministic planning tools, supplier and inventory records, resilience analysis, evidence discipline, observability, evaluation, and fail-closed governance while preserving strict human authority over binding commercial and operational actions.

It is a reference implementation for governed supply-chain planning, not a substitute for authorized procurement, logistics, quality, compliance, or business judgment.