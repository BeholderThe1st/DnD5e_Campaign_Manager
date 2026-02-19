# Negotiation System v1.5  
## Scene-Level Social Conflict Engine  
### Canonical Supplement to the Campaign Bible (LOCKED)

This document defines the **scene-level social conflict system** used during play and simulation.  
It supplements the Campaign Bible and Campaign Simulation Charter and is intentionally **non-persistent**.

Its purpose is to:
- Resolve **moment-to-moment social interactions**
- Preserve NPC agency and human behavior
- Produce **structured outputs** suitable for long-term campaign persistence
- Avoid trial-and-error social pressure
- Keep fiction and mechanics aligned

> **Important:**  
> This system does **not** own long-term memory, reputation, or faction logic.  
> It is designed to **emit persistence-relevant signals** for use by the campaign simulation layer.

---

## 1. Core Concepts

Social conflict is modeled along two independent axes:

### Intent
Represents how aligned the NPC is with the PCs’ desired outcome.

- Low Intent: resistant, opposed, hostile
- High Intent: cooperative, aligned, supportive

### Patience
Represents how much further pressure, probing, or engagement the NPC will tolerate.

- Low Patience: brittle, volatile, near collapse
- High Patience: calm, open, tolerant

Intent and Patience **must always be tracked separately**.

---

## 2. Scene Modes

Every social conflict operates in one of two modes.  
The mode must be declared or clearly inferred at scene start.

### Negotiation
- Goal: change terms, gain cooperation, reach agreement
- Primary axis: **Intent**
- Failure axis: **Patience**
- When Patience reaches 0, the negotiation ends immediately and conclusively

### Interrogation
- Goal: extract information under pressure
- Primary axis: **Patience**
- Patience reaching 0 does **not** end the scene
- Instead, it triggers resistance, shutdown, escalation, or forced compliance per NPC profile

---

## 3. NPC Scene Profiles

Each NPC participating meaningfully in a social scene must have, at minimum:

- Starting Intent
- Starting Patience
- Defensive Attribute (typically Insight; sometimes Deception, Resolve, or equivalent)
- Motivations
- Pitfalls
- Explicit Red Lines (boundaries that trigger override behavior)

These values are **scene-local** and may differ from long-term NPC state stored in campaign notes.

---

## 4. When a Roll Is Required

A roll is required when a PC action:

- Applies leverage, pressure, or urgency
- Attempts to change terms or outcomes
- Seeks information not freely offered
- Appeals to fear, loyalty, morality, reputation, or authority
- Attempts to bypass or undermine NPC control or boundaries

Pure roleplay without leverage does not require a roll.

---

## 5. Roll Resolution (Authoritative)

### Step 1 — Roll
- The PC rolls the appropriate social skill
- The NPC rolls their Defensive Attribute

### Step 2 — Calculate Margin
Margin = PC Roll − NPC Roll


### Step 3 — Determine Degree of Success

| Margin | Result |
|------|--------|
| ≤ −5 | Backfire |
| −4 to −1 | Failure |
| 0 to +3 | Soft Success |
| +4 to +7 | Strong Success |
| ≥ +8 | Breakthrough |

Natural 20 and Natural 1 apply as normal.

---

## 6. Mechanical Effects by Result

| Result | Intent Change | Patience Change |
|------|---------------|----------------|
| Backfire | −2 | −1 |
| Failure | 0 | −1 |
| Soft Success | +1 | −1 |
| Strong Success | +1 | 0 |
| Breakthrough | +2 | 0 |

All changes apply immediately.

---

## 7. Context Overrides (Fiction Supremacy Rule)

If a PC action:

- Violates an established NPC boundary
- Targets a protected individual (child, captive, dependent) without consent
- Publicly humiliates or undermines a core identity
- Escalates authority or force beyond conversational norms
- Triggers cultural, legal, or magical consent violations

The GM may override the degree of success **regardless of roll margin**.

Typical override effects include:
- Immediate Patience loss
- Conversion of a success into a failure
- Immediate negotiation collapse if Patience reaches 0

Overrides must be grounded in established fiction and world axioms.

---

## 8. Negotiation Collapse

When Patience reaches 0 in a Negotiation:

- The negotiation ends immediately and conclusively
- No further concessions are possible
- No further social rolls may resolve outcomes
- The NPC’s position is final for this scene

The scene may continue narratively, but the negotiation is over.

---

## 9. Interrogation Exception

In Interrogation mode:

- Patience reaching 0 does **not** end the scene
- It triggers a behavioral shift (shutdown, hostility, compliance, deflection, etc.)
- The response is defined by NPC profile and fiction

---

## 10. GM Authority Clause

This system is **deterministic by default**.

The GM:
- Is never required to invent outcomes post-roll
- May override results only when fiction clearly demands it
- Should always be able to justify outcomes via:
  - roll margin, or
  - explicit context override

---

## 11. Scene Context Requirements

When running this system, the GM should ensure appropriate context is provided:

**Always Required**
- Negotiation System v1.5
- Relevant NPC scene profiles

**Conditionally Required**
- Enchantment & Consent rules when:
  - mind-altering magic is possible, implied, or feared
  - consent or coercion is narratively relevant
  - cultural suspicion of enchantment may influence reactions

Campaign-level documents (factions, world axioms, simulation charter) are **not required** for scene resolution, but inform interpretation.

---

## 12. Persistence Signals (DM-Facing Output)

At the end of any meaningful social scene, the GM should record **Persistence Signals** for campaign use.

These are **outputs**, not mechanics.

### A. NPC Attitude Shifts
- Trust increased / decreased
- Defensive posture hardened / softened
- Willingness to engage privately vs publicly
- Emotional volatility changed

### B. Provisional Reputation Flags
Examples:
- Party perceived as honest, manipulative, coercive, threatening
- Specific PC flagged rather than entire party
- Localized perception only (not global truth)

### C. Information Exposure
- What the NPC now knows or believes
- What was voluntarily given vs coerced
- What suspicions were raised
- What secrets remain hidden

### D. Social Credit or Damage
- Respect earned or lost
- Emotional harm caused
- Boundaries crossed
- Unspoken debts or expectations created

These signals are handed off to the **campaign simulation layer**, which determines:
- persistence
- propagation
- decay
- factional impact

---

## Design Intent Statement

Negotiation System v1.5 exists to:

- Resolve social scenes cleanly and fairly
- Preserve human-feeling NPC behavior
- Prevent social save-scumming
- Support deterministic adjudication
- Provide clear handoff data for long-term world simulation

It is a **scene engine**, not a memory engine — and is designed to integrate cleanly into a living, evolving campaign world.

---

## Epistemic Limits, Disposition Change, and Agency Preservation

This system operates under the Campaign Simulation Charter and NPC Profile Template.

### Belief, Disposition, and Action
- Negotiation influences **decisions and short-term posture**, not immediate truth.
- NPCs act based on **beliefs and dispositions**, which may be flawed or incomplete.
- A single negotiation **cannot** instantly rewrite core identity, loyalty, or values.

### Gradual Disposition Change
- Repeated negotiations, sustained incentives, credible consequences, or lived outcomes
  MAY alter an NPC’s **disposition over time**.
- Such change must be:
  - Logically consistent with NPC history and motivation
  - Supported by in-world consequences
  - Incremental, not instantaneous

Disposition shifts are tracked narratively and mechanically across interactions.

### Hard Boundaries
Negotiation alone CANNOT:
- Override free will
- Erase memory
- Force belief in falsehood against lived evidence
- Compel action without perceived self-interest

Attempts to bypass these limits require enchantment, coercion, or explicit Canon mechanisms.

### Invalid States
This system is violated if:
- Negotiation is treated as mind control
- Single-roll outcomes permanently rewire allegiance without cause
- NPCs instantly “flip” absent sustained pressure or consequence

