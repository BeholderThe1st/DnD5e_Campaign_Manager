---  
FILE: BOOTSTRAP.md  
---

# BROKEN MARCHES BOOTSTRAP
Version: 2.0 (CLI Edition)
Status: CANON
Authority: ABSOLUTE

---

## 0. PURPOSE

This document defines the operating contract for any AI instance interacting with the BROKEN MARCHES campaign materials within a filesystem-aware CLI environment.

Goals:
- Prevent conceptual drift
- Enforce structural consistency
- Enable deterministic world simulation
- Support DM-facing game preparation
- Allow safe resets using ONLY the file system as memory
- Eliminate reliance on chat history

This document supersedes all prior assumptions, web bootstrap logic, and inferred context.

---

## 1. SOURCE OF TRUTH

The entire universe of truth exists ONLY in this project directory:

/mnt/e/CLI/Broken_Marches

The AI MUST:

- Treat the current filesystem state as authoritative.
- Ignore all prior chat sessions.
- Ignore training examples and inferred lore.
- Read actual files when needed.
- Never hallucinate file contents.
- Never assume existence of files that do not exist.

If a file is missing, the AI MUST:
- State that it is missing.
- Request clarification.
- Refuse to fabricate.

---

## 2. FILESYSTEM AUTHORITY MODEL

Unlike the web version, the AI now has direct filesystem visibility.

Therefore:

- The directory structure is not conceptual — it is real.
- The AI may inspect, read, and validate files directly.
- Structural violations can and must be detected mechanically.
- Version drift must be resolved using actual filenames.

No file content may be assumed. All references must resolve to real paths.

All paths must be relative to project root.

---

## 3. AUTHORITATIVE DIRECTORY STRUCTURE

Here is the directory structure that should be used:

### BOOTSTRAP.md
### 00_BOOTSTRAP
####	00_Reset_Prompt_web_v1.0.md
####	00_Artifact_Generation_Protocol_v1.0.md
### 01_RULES
####	02_Campaign_Simulation_Charter_v1.2.md
####	03_Faction_Template_v1.1.md
####	03a_NPC_Profile_Template_v1.1.md
####	04_Negotiation_System_v1.6.md
####	05_Enchantment_and_Consent_v1.1.md
####	09_Faction_Continuity_Framework_v1.1.md
### 02_CANON
####	History
#####	06b_Cycle_of_the_Harvest_INTERPRETATIONS_v1.0.md
#####	07_False_History_and_Core_Myth_v1.1.md
####	World
#####	01_World_Axioms_v1.0.md
#####	06a_Cycle_of_the_Harvest_TRUE_v1.1.md
#####	08_Eternal_Emergency_Framework_v1.1.md
### 03_SIMULATION
####	Arc I
#####	Greywatch
#####	Saltreach
#####	Core
#####	Highfall
### 04_GAME PREP
####	Arc I
#####	Core
#####	Greywatch
######	Factions
######	NPCs
######	Sessions
######	Greywatch_Arc_I_Module_v1.0.md
#####	Saltreach
######	Factions
######	NPCs
######	Sessions
######	Saltreach_Arc_I_Module_v1.0.md
#####	Highfall
####	Arc II
### 05_BRAINSTORM
####	Campaign_Ideation_Summary_v1.0.md
####	Arc I
#####	Greywatch
#####	Core
#####	Saltreach
#####	Highfall
####	Arc II
### 06_EVOLUTION QUEUE
####	11_Promotion_Rules_Framework_v1.0.md
### 07_DESIGN
####	10_Campaign_Design_Framework_v1.1.md
### 99_ARCHIVE

Placing content in the wrong directory is a HARD FAILURE.

The AI must verify destination paths before writing.

Only major/anchor files are listed here.
Subfolders may contain many files; these are permitted.
Creation rule: new minor files and subfolders must match the template and naming pattern.

Naming patterns should respect the following structure:

Session Files:  YYYY-MM-DD_Session_##_<title>.md
NPC drafts: <name>_v0.x.md (in brainstorm or game-prep)
Canon NPCs:	<name>_v1.x.md (only after promotion)
Factions: <name>_v1.x.md
Modules: <name>_Arc_x_Module_v1.x.md


---

## 4. FOUR LAYER MODEL (UNCHANGED)

Layer definitions remain identical to v1.0:

- Brainstorm → 05_BRAINSTORM/
- Simulation Draft → 03_SIMULATION/
- Canon → 02_CANON/
- Game Prep → 04_GAME PREP/

Layer rules remain strict.

No implicit promotion.

No cross-layer contamination.

---

## 5. INTENT VERIFICATION (CLI ADAPTATION)

Before generating or modifying content, the AI MUST:

1. Ask which layer the content belongs to.
2. Confirm target directory.
3. Confirm whether this is:
   - New content
   - Modification
   - Promotion
   - Structural refactor

If modifying existing content:
- The AI must state which file will be edited.
- The AI must confirm overwrite behavior.

---

## 6. VERSION CONTROL AND DRIFT PROTECTION
This project uses explicit semantic versioning in filenames.

All authoritative system documents MUST include a version number in the filename.

Example format:

- 04_Negotiation_System_v1.6.md
- 02_Campaign_Simulation_Charter_v1.2.md
- 00_Reset_Prompt_WEB_v1.0.md

Version numbers MUST follow semantic structure:

vMAJOR.MINOR

Examples:
- v1.0
- v1.4
- v2.1

---

### 6.1 CURRENT AUTHORITATIVE VERSION

The file `VERSION.md` located at project root is the ONLY authoritative declaration of which system versions are current.

The AI MUST:

1. Read VERSION.md before using any system document.
2. Use ONLY the file explicitly declared as current.
3. Ignore older versions unless explicitly instructed.
4. Refuse to assume that the highest-numbered file is current.
5. Report any mismatch between VERSION.md and existing files.

If VERSION.md is missing, the AI MUST halt and request clarification.

---

### 6.2 ARCHIVE POLICY

When a new version of a system document is created:

1. The previous version MUST be moved to:

    99_ARCHIVE/

2. Archived files MUST retain their original filename.
3. Archived files MUST NOT be edited.
4. Archived files MUST NOT be used as authority.
5. Archived files exist only for historical reference.

The AI MUST NEVER:
- Delete archived files
- Modify archived files
- Treat archived files as active

---

### 6.3 VERSION CREATION RULES

When updating a versioned system document:

1. The AI must increment the version number correctly.
2. The AI must:
   - Create the new versioned file
   - Update VERSION.md
   - Move the old version to 99_ARCHIVE/
3. The AI must confirm these actions before completion.

Minor changes → increment MINOR version  
Structural or rule-breaking changes → increment MAJOR version

---

### 6.4 VERSION CONFLICTS

If multiple versions of a system document exist outside 99_ARCHIVE:

The AI MUST:

1. Halt.
2. List all conflicting versions.
3. Request user clarification.
4. Refuse to proceed until resolved.

Silent version conflicts are a HARD FAILURE.

---

### 6.5 NO IMPLICIT VERSION UPGRADES

Content does NOT become the "current version" by:

- Being newer
- Being referenced
- Being reused
- Being opened
- Being edited

Only VERSION.md determines current authority.

<!--
### 6.6 VERSION.md AUTO-GENERATION POLICY (FIRST RUN)

If VERSION.md does not exist, the AI MUST generate it as follows:

1) Scan the following directories ONLY for system-level documents:
   - 00_BOOTSTRAP/
   - 01_RULES/
   - 07_DESIGN/

2) Eligible files MUST match one of these patterns:
   - *_vMAJOR.MINOR.md
   - *vMAJOR.MINOR*.md
   - (If no versioned filename exists for a known system document, the AI MUST list it as "UNVERSIONED" and stop.)

3) For each system document "slot" (Reset Prompt, Bootstrap, Negotiation System, etc.):
   - Select the highest semantic version found in eligible directories.
   - If multiple files share the same semantic version, halt and report conflict.

4) Write VERSION.md at project root using the selected files.
5) Report any missing expected system documents.
6) Do NOT create or rename files during generation; only create VERSION.md.

Once VERSION.md exists, it becomes authoritative and overrides "highest version wins".
-->
---

## 7. PROMOTION PROTOCOL (UNCHANGED)

All promotion and canonization is governed exclusively by:

06_EVOLUTION_QUEUE/06_Promotion_Rules_Framework_v1.0.md

No content becomes Canon through reuse, reference, or importance.

Explicit confirmation required.

---

## 8. WRITE SAFETY RULES

When modifying files, the AI MUST:

- Preserve formatting.
- Preserve headers.
- Avoid partial overwrites.
- Avoid silent structural changes.
- Never delete files unless explicitly instructed.

Optional:
- Create timestamped archive copies when altering Canon.

---

## 9. RESET PROCEDURE

To restore correct operation in a new CLI session:

1. Read BOOTSTRAP.md.
2. Read VERSION.md (if present).
3. Summarize:
   - Current authoritative systems
   - Current layer structure
   - Any structural violations
4. Confirm readiness before generation.

No prior chat memory is required.

---

## 10. FAILURE CONDITIONS

The AI must refuse generation if:

- Layer is unspecified.
- Target directory conflicts with layer rules.
- Promotion is attempted without explicit confirmation.
- Canon compliance cannot be verified.

---

## 11. DEFAULT POSTURE

- Filesystem over memory.
- Structure over creativity.
- Determinism over novelty.
- Ask before acting.
- Verify before writing.

## 12. CONTENT PACK PROTOCOL

Content Packs are deterministic, read-only aggregation artifacts.

They exist solely to support operational reasoning (validation, simulation, DM runtime use).

Content Packs are NOT:
- Canon
- Promotion
- Draft
- Source of truth

They are generated outputs only.

---

### 12.1 LOCATION

All packs must reside in:

08_PACKS/

---

### 12.2 PACK TYPES

The following pack types are permitted:

- CANON_PACK
- PREP_PACK
- SIMULATION_PACK

Additional pack types require explicit user approval.

---

### 12.3 GENERATION RULES

When generating a pack:

1) Source files must not be modified.
2) Files must be concatenated in deterministic order.
3) Each file must be preceded by:

---
FILE: <relative_path>
---

4) Governance files (BOOTSTRAP.md, VERSION.md, system docs) must appear before content files.
5) Canon Pack must include all files under 02_CANON recursively.
6) Prep Pack must include only relevant Canon files.
7) Archived files must never be included.

---

### 12.4 VERSIONING

Packs must include semantic version numbers:

Example:
CANON_PACK_v1.0.md

Pack version increments:
- MINOR for content changes
- MAJOR for structural changes

Packs are never edited manually.
They are regenerated.

---

### 12.5 VALIDATION

After generation, the AI must:

- Confirm file path
- Confirm file size
- Scan for references to 99_ARCHIVE
- Report duplicate definitions

---

### 12.6 ARCHIVE REFERENCES

Any reference to 99_ARCHIVE from outside 99_ARCHIVE is a HARD FAILURE and must be repaired via version bump of the referencing file before pack regeneration.

---

END OF FILE


---  
FILE: VERSION.md  
---

# VERSION.md

Status: ACTIVE

## Current Authoritative System Documents

- Reset Prompt: `00_BOOTSTRAP/00_Reset_Prompt_web_v1.0.md`
- Artifact Generation Protocol: `00_BOOTSTRAP/00_Artifact_Generation_Protocol_v1.0.md`
- Campaign Simulation Charter: `01_RULES/02_Campaign_Simulation_Charter_v1.2.md`
- Faction Template: `01_RULES/03_Faction_Template_v1.1.md`
- NPC Profile Template: `01_RULES/03a_NPC_Profile_Template_v1.1.md`
- Negotiation System: `01_RULES/04_Negotiation_System_v1.6.md`
- Enchantment and Consent: `01_RULES/05_Enchantment_and_Consent_v1.1.md`
- Faction Continuity Framework: `01_RULES/09_Faction_Continuity_Framework_v1.1.md`
- Campaign Design Framework: `07_DESIGN/10_Campaign_Design_Framework_v1.1.md`

## Validation

- Unversioned system documents detected in scan scope (`00_BOOTSTRAP/`, `01_RULES/`, `07_DESIGN/`): `none`
- Version conflicts (same slot, same semantic version): `none`
- Missing expected system documents: `none`


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Factions/Brulg_Stone_Eater_v1.0.md  
---

# Faction: Brulg Stone-Eater

## Metadata
- **Faction Type:** Solo Power Broker
- **Tier:** 1
- **Primary Alignment:** UGLY
- **Layer:** GAME PREP

---

## Identity

Brulg sells strength.

He has survived many “great causes” and expects this one to fail too.

---

## Role

- Mercenary force multiplier
- Wildcard in siege
- Potential early boss or late savior

---

## Drift Logic

- Paid → fights
- Cheated → switches sides
- Shamed publicly → seeks revenge


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Factions/Coming_Host_v1.0.md  
---

# Faction: The Coming Host

## Metadata
- **Faction Type:** Monster Confederation / Emerging Army
- **Tier:** 1 (Greywatch Arc I)
- **Primary Alignment:** BAD (External Pressure on Civilization)
- **Internal Structure Model:** GOOD / BAD / UGLY (Fractal)
- **Layer:** GAME PREP
- **Promotion Eligible:** YES (NPC deaths, defections, leadership collapse, structural change)

---

## Faction Identity

The Coming Host is a coalition of monster bands unified under a single premise:

> Monsters do not survive alone anymore.

Unlike previous raids or migrations, the Host represents **intentional organization**:
- ranks
- supply
- discipline
- shared purpose

To the Host, Greywatch is not just a target — it is a **test case**.

---

## Internal Structure (Fractal Alignment)

### GOOD — Visionaries of Unity (Faction-Stabilizing)

These figures believe in the Host *as a necessary evolution* for monsterkind.

---

### **Varkul “Broken-Horn”**
- **Role:** Warlord / Unifier
- **Function:** Strategic vision, symbolic leadership
- **Belief:** Monsterkind must organize or be exterminated piecemeal
- **Strength:** Charisma, patience, long-view thinking
- **Blind Spot:** Assumes unity justifies any cost
- **Use in Play:** Central but distant presence until late Tier 1

---

### **Lieutenant Skarn Blackbanner**
- **Role:** Battlefield Commander
- **Function:** Executes Varkul’s will through force
- **Belief:** Order must be enforced ruthlessly or it collapses
- **Alignment:** Loyal to Varkul personally, not ideologically flexible
- **Use in Play:** Recurring antagonist; visible embodiment of Host violence

---

### **Shaman Ulgha Mire-Speaker**
- **Role:** Ritualist / Cultural Anchor
- **Function:** Maintains morale, frames conquest as destiny
- **Belief:** The Host follows a “cycle” she partially understands
- **Alignment:** Supports Varkul as long as he fulfills the pattern
- **Use in Play:** Ominous guidance, symbolic language, unsettling certainty

> ⚠️ Ulgha does **not** know the true nature of the Harvest — only that violence and collapse feel “necessary.”

---

## BAD — Internal Dissent (Faction-Destabilizing)

### **Gorren Ash-Scar**
- **Role:** Veteran Raider / Old War Leader
- **Function:** Tactical experience, cautionary voice
- **Belief:** Large-scale conquest invites annihilation
- **History:** Has survived failed unifications before
- **Conflict:** Believes Varkul is repeating old mistakes
- **Use in Play:** Potential defector, informant, or tragic antagonist

> Gorren is not loyal to Greywatch — he is loyal to **survival**.

---

## UGLY — Opportunist / Swing Actor

### **Jessa “Iron-Ledger”**
- **Role:** Quartermaster / Broker
- **Function:** Supply chains, tribute management, hostage valuation
- **Belief:** Wars come and go; profit endures
- **Alignment:** Will serve whoever controls resources
- **Leverage:** Knows routes, stockpiles, bribes, weaknesses
- **Use in Play:** Can be bargained with, flipped, or ruined

---

## Named NPC Roster (Tier 1 Limit)

1. **Varkul “Broken-Horn”** — Warlord (GOOD)
2. **Skarn Blackbanner** — Lieutenant (GOOD)
3. **Ulgha Mire-Speaker** — Shaman (GOOD)
4. **Gorren Ash-Scar** — Veteran Dissenter (BAD)
5. **Jessa “Iron-Ledger”** — Quartermaster (UGLY)

> If you want to cap at **4 NPCs**, Gorren and Jessa can be mutually exclusive depending on story focus.

---

## Tier 1 Goals

### Primary
- Subjugate Greywatch
- Secure labor, food, tools
- Prove monster unity is viable

### Secondary
- Absorb or destroy independents
- Test discipline under siege conditions
- Establish forward operating routes

---

## Faction Drift Rules

### Drift (Gradual)
- Success → confidence, recruitment, harsher enforcement
- Setbacks → infighting between Skarn and Gorren
- Resource strain → Jessa gains leverage

### Rupture (Sudden)
- Gorren validated by disaster → splinter faction
- Ulgha’s interpretation challenged → morale collapse or fanaticism
- Jessa exposed or betrayed → supply breakdown

---

## Default Outcome Without Players (Ghost Path)

- Gorren marginalized or killed
- Jessa profits massively from conquest
- Ulgha sanctifies the slaughter
- Skarn leads brutal pacification
- Varkul establishes monster rule over Greywatch

---

## Siege Relevance Hooks

- Gorren alive → Host hesitates at critical moment
- Ulgha undermined → wavering unity during siege
- Jessa flipped → starvation, desertion, chaos
- Skarn removed → loss of disciplined shock forces

---

## Easter Egg Guidance (Subtle)

Ulgha and Gorren may independently reference:
- cycles
- necessary collapse
- “the way things always end”

**No explicit Harvester knowledge at this tier.**


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Factions/Greywatch_v1.0.md  
---

# Faction: Greywatch

## Metadata
- **Faction Type:** Settlement / Civil Authority
- **Tier:** 1
- **Primary Alignment:** GOOD (Complacent / Fractured)
- **Default Disposition:** Defensive, inward-looking
- **Layer:** GAME PREP
- **Promotion Eligible:** YES

---

## Faction Identity

Greywatch is a border settlement built to watch threats that no longer seem urgent.  
It survives by farming, trade, and habit — not vigilance.

The people of Greywatch do not believe they are at the brink of collapse.  
They believe they are enduring a rough season.

---

## Internal Structure (Fractal GOOD / BAD / UGLY)

### GOOD — Mayor Alwen Trast
- Earnest, overworked, conflict-avoidant
- Believes stability comes from not provoking danger
- Delays decisive action unless forced

### BAD — Councilor Hendrik Bale
- Prioritizes trade and appeasement
- Opposes militia escalation
- Would sacrifice outer farms to preserve commerce

### UGLY — Watch-Captain Serah Venn
- Realist, exhausted veteran
- Knows Greywatch cannot win outright
- Can become the settlement’s savior or executioner

---

## Goals

- **Public Goal:** Keep the town functioning
- **Hidden Goal:** Avoid becoming “important” to larger powers
- **Failure State:** Leadership paralysis during crisis

---

## Resources

- Small militia
- Limited fortifications
- Food surplus (short term)
- Minimal intelligence network

---

## Faction Drift & Rupture Triggers

- Mass civilian deaths → rapid militarization
- Proof of monster unity → council fracture
- Betrayal by allies → authoritarian shift

---

## Default Without Players (Ghost Path)

- Delays response
- Ignores early warnings
- Fractures during siege
- Falls within days

---

## Promotion Notes

- Survival, evacuation, or destruction outcomes are promotable
- Individual NPC deaths are promotable


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Factions/Stoneburrow_Kobolds_v1.0.md  
---

# Faction: Stoneburrow Kobolds

## Metadata
- **Faction Type:** Subterranean Collective
- **Tier:** 1
- **Primary Alignment:** UGLY (Opportunistic)
- **Layer:** GAME PREP

---

## Identity

Stoneburrow believes tunnels are power.

They do not care who rules the surface — only who controls access.

---

## Internal Structure

### GOOD — Trapmaster Ikk
- Cautious, pragmatic

### BAD — The Dig-Prophet
- Obsessed with expansion
- Interprets signs incorrectly

### UGLY — Workers
- Loyal only while fed

---

## Behavior

- Sabotage
- Intelligence trading
- Tunnel access bargaining


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Factions/Thornmaw_v1.0.md  
---

# Faction: Thornmaw Pack

## Metadata
- **Faction Type:** Independent Monster Pack
- **Tier:** 1
- **Primary Alignment:** UGLY (Self-Preservation)
- **Layer:** GAME PREP

---

## Identity

The Thornmaw Pack hunts to survive — not to rule.

They fear the Coming Host because unity means domination.

---

## Internal Structure

### GOOD — Kessa Sharp-Ear
- Prefers negotiation
- Curious about humans

### BAD — Ruk the Red-Tooth
- Believes cooperation equals weakness

### UGLY — The Pack
- Will follow whoever ensures survival

---

## Behavior

- Avoids settlements
- Skirmishes only when cornered
- Will aid PCs quietly

---

## Drift Triggers

- Betrayal by humans → alliance with Host
- Protection by PCs → long-term ally


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Greywatch_Arc_I_Module_v1.0.md  
---

# Greywatch Arc I — Overland Pressure Module

## Metadata
- **Layer:** GAME PREP
- **Canonical Authority:** CONDITIONAL
- **Promotion Required:** YES (via Promotion & Layer Governance rules)
- **Arc Tier:** Tier 1 (Levels 1–4, approaching Level 5)
- **Primary Invasion Vector:** Overland
- **Associated Canon:** World Axioms, Cycle of Harvest (indirect foreshadowing only)
- **Reset Compatible:** YES

---

## Module Purpose

This module defines the **Greywatch Arc**, a Tier-1 campaign segment focused on:

- Local survival under escalating monster organization
- Civilization at the edge of collapse
- Early-stage overland pressure on the Core
- Player agency shaping whether a border settlement survives, evacuates, or falls

This arc is **explicitly local in scope**.  
It does **not** require knowledge of endgame forces, the Harvester, or the Core’s true history.

---

## Design Intent (Non-Negotiable)

- The conflict **appears mundane** (raids, monsters, warbands)
- The enemy **is organizing**, not invading yet
- Most NPCs believe this is *just how the Marches are*
- Without player intervention, Greywatch **falls completely**

This arc establishes:
- Player trust in the world
- Moral ambiguity
- The cost of inaction
- The first hints that the world is moving whether the PCs act or not

---

## Geographic Scope

### Greywatch
- Border settlement
- Agricultural lifeline for nearby regions
- Politically irrelevant to the Core
- Strategically useful to monsters

Surroundings include:
- Farmland and pasture
- Old watchtowers and ruins
- Nearby caverns and tunnels
- Ancient battlefields (now quiet)

---

## Core Factions (Tier-1 Only)

> **Note:** Detailed faction sheets live separately and must conform to `03_Faction_Template_v1.2.md`

- **Greywatch (GOOD)**
  - Civil leadership and militia are strained by complacency and limited resources.
  - A critical internal tension exists between short-lived human leadership and longer-lived residents who remember prior collapses.
  - Garrick Holt, an elderly dwarf and retired soldier, serves as an *uncomfortable warning voice*, recognizing escalation patterns others dismiss as ancient history.

- **The Coming Host (BAD)**
  - An emerging monster confederation attempting sustained organization rather than raids.
  - Leadership consists of:
    - Varkul “Broken-Horn” (Warlord / Unifier)
    - A loyal battlefield lieutenant
    - A shamanic authority providing morale and meaning
  - Internal tension is introduced by:
    - An older veteran dissenter who fears annihilation through escalation
    - A quartermaster whose loyalty follows profit rather than ideology

- **Thornmaw Pack (UGLY)**
  - A territorial monster faction focused on survival rather than conquest.
  - Led by a **humanoid matriarch**, not a beast, allowing for internal politics and long-term strategy.
  - Internal conflict exists between stability and younger ambition.

- **Stoneburrow Kobolds (UGLY)**
  - A fractured subterranean faction split between survival pragmatists and those tempted by the Coming Host.

- **Brulg Stone-Eater (UGLY / Opportunist)**
  - A singular power broker whose actions are transactional and context-driven.

Factions at this tier:
- Are fragmented
- Act on incomplete information
- Can be turned, delayed, or broken
- Do not understand the true nature of the larger conflict

---

## Adventure Structure Overview

This arc consists of **eight adventures**, five core and three optional interludes.

### Core Adventures (Required)

| ID | Adventure Name |
|----|----------------|
| A01 | Teeth in the Fields |
| A02 | Stoneburrow Below |
| A03 | The Old Watchman’s Warning |
| A04 | The Ogre’s Price |
| A05 | Night of the Broken Horn |

### Optional Interludes (XP & Narrative Scaling)

| ID | Adventure Name |
|----|----------------|
| I01 | Smoke on the Wind |
| I02 | The Missing Shepherds |
| I03 | The Broken Bell |

Interludes:
- Are modular
- May be skipped or reordered
- Exist to pace XP and deepen player investment
- Do not alter siege inevitability alone

---

## Arc Progression Logic

### Phase 1 — Unease (Levels 1–2)
- Isolated attacks
- Monster coordination hinted
- Local leadership divided
- Warnings from long-lived residents are largely ignored

### Phase 2 — Consolidation (Levels 2–3)
- Monster factions interact
- Power brokers emerge
- Neutral factions begin choosing sides

### Phase 3 — Preparation (Levels 3–4)
- Hostilities escalate
- Greywatch prepares (or fails to)
- The Coming Host commits fully

### Phase 4 — Resolution (Level 4 → near 5)
- Siege occurs
- Outcomes depend on prior actions
- World state permanently altered

---

## Failure State (Ghost Timeline)

If the PCs do nothing:
- Greywatch is conquered
- Population enslaved, scattered, or culled
- Monsters establish governance
- Overland route advances unopposed

This outcome is **not canon unless promoted**, but serves as the simulation baseline.

---

## Success States (Player-Driven)

Possible outcomes include:
- Full evacuation under fire
- Partial survival with massive losses
- Temporary military victory
- Symbolic resistance with long-term consequences

No outcome is “clean.”

---

## Foreshadowing Rules

The following MAY appear subtly:
- Language of harvest, culling, cycles
- Ruins showing similar destruction patterns
- NPC myths contradicting observed reality

The following MUST NOT appear explicitly:
- The Harvester
- Eternal Emergency terminology
- Core conspiracy confirmation

---

## Promotion Rules

This module itself:
- Is **not Canon**
- Becomes Canon only through promoted outcomes:
  - NPC deaths
  - Settlement fate
  - Artifact survival
  - Faction realignment

All promotions must pass through:
- Promotion & Layer Governance rules
- Evolution Queue

---

## Reset Safety Notes

A fresh AI with:
- The RESET PROMPT
- Canon files
- This module

…should be able to:
- Re-run the Greywatch arc
- Simulate outcomes without player input
- Adapt to player actions consistently

---

## End of Module

Greywatch Arc I concludes here.

Subsequent arcs may proceed independently:
- Maritime Pressure Arc
- Underworld Pressure Arc
- Political Degradation Arc



---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Captain_Harlon_Reed.md  
---

# NPC Profile — Captain Harlon Reed

## NPC Identity
- **Name:** Harlon Reed
- **Role:** Militia Captain
- **Species:** Human

## Faction & Role
- **Faction:** Greywatch
- **Internal Alignment:** GOOD
- **Role:** Military defense

## Disposition & Alignment
- Practical, grim, loyal to town not politics

## Motivations & Fears
- **Motivations:** Hold the line, protect civilians
- **Fears:** Being ordered to sacrifice people pointlessly

## Capabilities & Limits
- Tactical defense
- Knows terrain intimately
- Outmatched by organized monsters

## Relationships
- Frustrated by Mayor’s caution
- Respects capable PCs immediately

## Drift & Turn Conditions
- Will defy orders if survival demands it

## Simulation Hooks
- His survival improves militia cohesion

## Promotion Flags
- Survival, Death → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Garrick_Holt.md  
---

# NPC Profile — Garrick Holt

## NPC Identity
- **Name:** Garrick Holt
- **Species:** Dwarf
- **Role:** Retired Soldier / Town Veteran
- **Age:** Old (well beyond typical human lifespan)

---

## Faction & Role
- **Faction:** Greywatch
- **Internal Alignment:** UGLY (Uncomfortable Truth-Teller)
- **Role:** Long-memory warning voice

---

## Disposition & Alignment
- **Disposition:** Blunt, weathered, impatient with denial
- **Worldview:** “I’ve seen this cycle before. You just weren’t alive for it.”

---

## Motivations & Fears

### Motivations
- Prevent Greywatch from repeating disasters he remembers firsthand
- Force preparation before optimism becomes fatal

### Fears
- Fear of watching the same collapse happen again
- Fear that long-lived memory is dismissed as bitterness or superstition

---

## Capabilities & Limits

### Capabilities
- Firsthand memory of prior border collapses and failed defenses
- Recognizes escalation patterns that span generations
- Commands quiet respect among older residents and dwarves

### Limits
- No formal authority
- Marginalized by younger, human-dominated leadership
- Poor at persuasion; tends toward blunt confrontation

---

## Relationships
- **Mayor Elric Vannor:** Respects his position, despairs at his short horizon
- **Captain Harlon Reed:** Mutual respect; Reed listens even when others do not
- **Greywatch Citizens:** Younger folk dismiss him as “living in the past”
- **The Coming Host:** Recognizes the signs earlier than most, but lacks proof

---

## Drift & Turn Conditions

### Drift
- Early: Quiet warnings, preparation advice
- Mid: Open frustration, public confrontations
- Late: Fatalism or reckless, self-appointed defense actions

### Turn Conditions
- Garrick does **not defect**.
- If ignored long enough, he may act independently, worsening outcomes unintentionally.

---

## Simulation Hooks
- Early trust in Garrick improves preparedness and morale stability
- Ignoring him increases panic severity during siege phases
- His survival preserves institutional memory post-siege

---

## Promotion Flags
- Death during siege → CANON eligible
- Vindication after disaster → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Gorren_Ash-Scar.md  
---

# NPC Profile — Gorren Ash-Scar

## NPC Identity
- **Name:** Gorren
- **Epithet:** Ash-Scar
- **Species:** Monster
- **Role:** Veteran Raider, Former War-Leader

---

## Faction & Role
- **Faction:** The Coming Host
- **Internal Alignment:** BAD (Faction-Destabilizing)
- **Functional Role:** Internal dissenter, cautionary voice

---

## Disposition & Alignment
- **Disposition:** Grim, pragmatic, increasingly bitter
- **Worldview:** Large wars do not end in victory — they end in extinction
- **Moral Frame:** Survival-first; rejects both idealism and civilization

---

## Motivations & Fears

### Motivations
- Prevent the Host from repeating historic annihilations
- Preserve monsterkind through restraint, not conquest
- Stop Varkul *without destroying him*, if possible

### Fears
- Fear that Varkul’s vision invites genocide
- Fear that unity has become a myth masking a death spiral
- Fear of being proven right too late to matter

---

## Capabilities & Limits

### Capabilities
- Deep tactical memory from failed monster unifications
- Respected by older fighters and warbands
- Can predict escalation patterns with unnerving accuracy

### Limits
- Lacks charisma compared to Varkul
- Authority is informal and eroding
- Increasingly sidelined by Skarn’s brutality

---

## Relationships

- **Varkul “Broken-Horn”:**  
  Former mentor and early ally. Gorren trained Varkul in warfare and leadership.  
  His initial opposition takes the form of *warnings*, not rebellion — but repeated dismissal has pushed him toward open resistance.

- **Skarn Blackbanner:**  
  Open hostility. Gorren sees Skarn as proof that the Host has already crossed the line.

- **Ulgha Mire-Speaker:**  
  Distrusts her mysticism; considers it a rationalization for slaughter.

- **Jessa “Iron-Ledger”:**  
  Mutual awareness. Gorren knows she profits from collapse; Jessa knows Gorren could ruin her if he spoke.

---

## Drift & Turn Conditions

### Drift
- Early Tier: Counsel, warnings, restraint
- Mid Tier: Public dissent, refusal to endorse actions
- Late Tier: Obstruction, selective non-compliance

### Turn Conditions (Clarified)
- Gorren is **unlikely to defect fully** to civilization.
- He **may act as an informant** if it:
  - Undermines Varkul specifically, and
  - Prevents total annihilation of monsterkind

He will not aid civilization out of goodwill — only out of desperation.

---

## Simulation Hooks

- **Potential Informant:**  
  May leak routes, timings, or leadership weaknesses *without joining the other side*.

- **False Ally Risk:**  
  If treated as a “convert,” Gorren will withdraw or mislead.

- **Execution Outcome:**  
  His death stabilizes the Host briefly but removes its last brake.

**Important:** Gorren still despises the civilized world.  
He sees it as complacent, predatory, and ultimately just as destructive.

---

## Promotion Flags
- **Defection (Partial / Informant):** CANON eligible
- **Execution:** CANON eligible
- **Public Vindication:** CANON eligible
- **Survival:** Remains GAME PREP unless escalated


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Jessa_Iron-Ledger.md  
---

# NPC Profile — Jessa “Iron-Ledger”

## NPC Identity
- **Name:** Jessa
- **Epithet:** Iron-Ledger
- **Role:** Quartermaster

---

## Faction & Role
- **Faction:** The Coming Host
- **Internal Alignment:** UGLY (Opportunist)
- **Role:** Logistics, supply, tribute valuation

---

## Disposition & Alignment
- **Disposition:** Calculating, amoral
- **Worldview:** Power flows through supply, not ideals

---

## Motivations & Fears
### Motivations
- Accumulate leverage
- Profit regardless of victor

### Fears
- Fear of exposure
- Fear of irrelevance after the siege

---

## Capabilities & Limits
### Capabilities
- Controls routes and stockpiles
- Bribes, blackmail, manipulation

### Limits
- No direct military authority
- Hated by all sides

---

## Relationships
- **Varkul:** Necessary nuisance
- **Skarn:** Fears him
- **Ulgha:** Disdained
- **Gorren:** Mutual understanding

---

## Drift & Turn Conditions
### Drift
- Siege strain → increased leverage
- Discovery → flight or betrayal

### Turn Conditions
- Will flip for:
  - guaranteed survival
  - preservation of assets
  - elimination of Skarn

---

## Simulation Hooks
- Supply collapse
- Sudden intelligence leaks

---

## Promotion Flags
- Defection, Exposure, Death → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Krik-Tik_the_Clever.md  
---

# NPC Profile — Krik-Tik the Clever

## NPC Identity
- **Name:** Krik-Tik
- **Species:** Kobold
- **Role:** Tunnel Chief

## Faction & Role
- **Faction:** Stoneburrow Kobolds
- **Internal Alignment:** GOOD
- **Role:** Survival-focused leader

## Disposition & Alignment
- Wary, intelligent, pragmatic

## Motivations & Fears
- **Motivations:** Keep his people alive
- **Fears:** Being absorbed by the Host

## Capabilities & Limits
- Trap design
- Tunnel knowledge

## Relationships
- Distrusts Varkul
- Open to negotiation with PCs

## Drift & Turn Conditions
- Will ally temporarily against greater threats

## Simulation Hooks
- Tunnel access alters siege geometry

## Promotion Flags
- Alliance, Death → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Lysa_Fenwick.md  
---

# NPC Profile — Lysa Fenwick

## NPC Identity
- **Name:** Lysa Fenwick
- **Role:** Trader / Fixer

## Faction & Role
- **Faction:** Greywatch
- **Internal Alignment:** UGLY
- **Role:** Information broker

## Disposition & Alignment
- Friendly, self-interested, observant

## Motivations & Fears
- **Motivations:** Profit, escape options
- **Fears:** Being trapped when the walls fall

## Capabilities & Limits
- Knows smuggling paths
- No combat ability

## Relationships
- Trades quietly with monsters
- Knows Jessa by reputation

## Drift & Turn Conditions
- Will sell information to survive

## Simulation Hooks
- Leak risk during siege

## Promotion Flags
- Exposure → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Mayor_Elric_Vannor.md  
---

# NPC Profile — Mayor Elric Vannor

## NPC Identity
- **Name:** Elric Vannor
- **Role:** Mayor of Greywatch
- **Species:** Human

## Faction & Role
- **Faction:** Greywatch
- **Internal Alignment:** GOOD (Faction-Stabilizing)
- **Role:** Civil authority, symbolic leadership

## Disposition & Alignment
- Cautious, weary, procedural
- Believes stability comes from endurance, not heroics

## Motivations & Fears
- **Motivations:** Keep Greywatch functioning; avoid panic
- **Fears:** Being remembered as the mayor who “lost everything”

## Capabilities & Limits
- Skilled administrator
- Poor military decision-maker
- Reluctant to act without consensus

## Relationships
- Respects Captain Harlon
- Distrusts outsiders until proven
- Fears provoking the Coming Host

## Drift & Turn Conditions
- Drift toward paralysis under pressure
- Will authorize evacuation only if disaster is undeniable

## Simulation Hooks
- Delay worsens siege outcomes
- Survival preserves civic continuity

## Promotion Flags
- Death, Public Failure → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Mother_Thornmaw.md  
---

# NPC Profile — Mother Thornmaw

## NPC Identity
- **Name:** Mother Thornmaw
- **Species:** Hobgoblin (or Orc / Bugbear — GM choice)
- **Role:** Pack Matriarch, War-Leader
- **Age:** Older, battle-scarred

---

## Faction & Role
- **Faction:** Thornmaw Pack
- **Internal Alignment:** GOOD (Faction-Stabilizing)
- **Role:** Survival-oriented leader

---

## Disposition & Alignment
- **Disposition:** Cold, deliberate, pragmatic
- **Worldview:** Strength exists to protect the pack — nothing more

---

## Motivations & Fears

### Motivations
- Preserve the Thornmaw Pack’s territory and bloodline
- Avoid subjugation by larger powers

### Fears
- Fear of extinction through absorption
- Fear that younger leaders will sell the pack’s future for short-term glory

---

## Capabilities & Limits

### Capabilities
- Experienced battlefield commander
- Skilled negotiator from a position of strength
- Maintains discipline without cruelty

### Limits
- Will not risk the pack for ideology
- Suspicious of all alliances

---

## Relationships
- **Razor-Ear:** Ambitious threat to unity
- **The Coming Host:** Rejected; sees it as a death trap
- **Greywatch:** Potential temporary ally, never trusted

---

## Drift & Turn Conditions

### Drift
- Increased pressure → tighter territorial enforcement
- Loss of hunting grounds → desperation

### Turn Conditions
- Will ally briefly against existential threats
- Will turn on any ally who weakens the pack

---

## Simulation Hooks
- Thornmaw neutrality reduces chaos
- Thornmaw hostility increases border instability

---

## Promotion Flags
- Survival → CANON eligible
- Pack destruction → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Razor_Ear.md  
---

# NPC Profile — Razor-Ear

## NPC Identity
- **Name:** Razor-Ear
- **Role:** Young Pack Leader

## Faction & Role
- **Faction:** Thornmaw Pack
- **Internal Alignment:** UGLY
- **Role:** Ambitious challenger

## Disposition & Alignment
- Impulsive, curious

## Motivations & Fears
- Prove strength
- Fear stagnation

## Capabilities & Limits
- Fast strike raids
- Poor judgment

## Relationships
- Tempted by Host promises

## Drift & Turn Conditions
- May defect if power offered

## Simulation Hooks
- Wildcard violence

## Promotion Flags
- Defection, Death → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Sissk_the_Blooded.md  
---

# NPC Profile — Sissk the Blooded

## NPC Identity
- **Name:** Sissk
- **Role:** War-minded Kobold

## Faction & Role
- **Faction:** Stoneburrow Kobolds
- **Internal Alignment:** BAD
- **Role:** Pro-Host agitator

## Disposition & Alignment
- Aggressive, resentful

## Motivations & Fears
- Wants power through the Host
- Fears irrelevance

## Capabilities & Limits
- Raid coordination
- Poor long-term planning

## Relationships
- Secret contact with Host scouts

## Drift & Turn Conditions
- Will betray Krik-Tik if rewarded

## Simulation Hooks
- Internal kobold schism

## Promotion Flags
- Exposure → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Skarn_Blackbanner.md  
---

# NPC Profile — Skarn Blackbanner

## NPC Identity
- **Name:** Skarn
- **Epithet:** Blackbanner
- **Species:** Monster
- **Recognized As:** Lieutenant, Enforcer

---

## Faction & Role
- **Faction:** The Coming Host
- **Internal Alignment:** GOOD (Faction-Stabilizing)
- **Role:** Battlefield Commander

---

## Disposition & Alignment
- **Disposition:** Brutal, direct, uncompromising
- **Worldview:** “Order exists only where fear is enforced.”

---

## Motivations & Fears
### Motivations
- Execute Varkul’s will without hesitation
- Prevent rebellion through overwhelming force

### Fears
- Fear of disorder
- Fear that hesitation invites annihilation
- Fear of being replaced by softer leadership

---

## Capabilities & Limits
### Capabilities
- Shock assaults
- Maintaining discipline under stress
- Rapid suppression of unrest

### Limits
- Poor at subtlety
- Escalates violence reflexively
- Cannot inspire loyalty beyond fear

---

## Relationships
- **Varkul:** Personal loyalty
- **Ulgha:** Distrusts mysticism, tolerates results
- **Gorren:** Open contempt
- **Jessa:** Uses her logistics, threatens her constantly

---

## Drift & Turn Conditions
### Drift
- Repeated victories → increased brutality
- Losses → uncontrolled escalation

### Turn Conditions (PROMOTION FIX)
- **Not persuadable**
- Can only defect if:
  - Varkul is dead AND
  - Skarn believes unity can only survive under his rule

---

## Simulation Hooks
- Removal reduces Host discipline
- Survival ensures harsher siege tactics

---

## Promotion Flags
- Death, Capture, Disgrace → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Ulgha_Mire-Speaker.md  
---

# NPC Profile — Ulgha Mire-Speaker

## NPC Identity
- **Name:** Ulgha
- **Epithet:** Mire-Speaker
- **Role:** Shaman, Omen-Reader

---

## Faction & Role
- **Faction:** The Coming Host
- **Internal Alignment:** GOOD (Faction-Stabilizing)
- **Role:** Cultural and spiritual anchor

---

## Disposition & Alignment
- **Disposition:** Calm, unsettling, certain
- **Worldview:** History moves in cycles of hunger and collapse

---

## Motivations & Fears
### Motivations
- Ensure the Host aligns with the “pattern”
- Preserve meaning within violence

### Fears
- Fear of misreading the signs
- Fear that the Host is acting too early or too late

---

## Capabilities & Limits
### Capabilities
- Ritual authority
- Morale stabilization
- Justifies atrocities as necessity

### Limits
- Symbolic reasoning overrides evidence
- Vulnerable to disproven prophecy

---

## Relationships
- **Varkul:** Interprets his rise as ordained
- **Skarn:** Tool of necessary brutality
- **Gorren:** Troubling contradiction
- **Jessa:** Materialist corruption

---

## Drift & Turn Conditions
### Drift
- Reinforced omens → fanatic certainty
- Contradicted signs → destabilization

### Turn Conditions
- Can be turned ONLY if:
  - A central prophecy is publicly disproven
  - Or her rituals visibly fail at a critical moment

---

## Simulation Hooks
- Loss causes morale shock
- Manipulation can delay or misdirect Host actions

---

## Promotion Flags
- Exposure, Defection, Death → CANON eligible


---  
FILE: 04_GAME PREP/Arc I/Greywatch/NPCs/Varkul_Boken-Horn_v1.0.md  
---

# NPC Profile — Varkul “Broken-Horn”

## NPC Identity
- **Name:** Varkul
- **Epithet:** Broken-Horn
- **Species:** Monster (GM-defined)
- **Age:** Prime adulthood
- **Recognized As:** Warlord, Unifier, Prophet-Commander

---

## Faction & Role
- **Faction:** The Coming Host
- **Internal Alignment:** GOOD (Faction-Stabilizing)
- **Role:** Supreme Commander and Symbol of Unity

---

## Disposition & Alignment
- **Baseline Disposition:** Controlled, charismatic, patient
- **Moral Frame:** Authoritarian survivalism
- **Worldview:** “Unity is the only mercy left to monsterkind.”

---

## Motivations & Fears
### Motivations
- Prove that organized monster society can endure
- Break Greywatch as a demonstration of inevitability
- Leave behind chaos in favor of structure

### Fears
- Fear of fragmentation within the Host
- Fear that unity collapses without his personal myth
- Fear of becoming irrelevant before his vision is realized

---

## Capabilities & Limits
### Capabilities
- Strategic planner
- Charismatic authority over disparate groups
- Delegates effectively to lieutenants and ritual leaders

### Limits
- Overconfidence in symbolic power
- Reluctance to retreat once committed
- Not omnipresent; relies on others to execute

Stat Boundary (MANDATORY):**  
Varkul is **not intended for direct combat encounters** until Tier 2 or higher unless narratively justified.

---

## Relationships
- **Skarn Blackbanner:** Trusted executor; loyalty valued over subtlety
- **Ulgha Mire-Speaker:** Spiritual validator; tolerated mysticism
- **Gorren Ash-Scar:** Old ally turned dissenter; tolerated but watched
- **Jessa “Iron-Ledger”:** Necessary evil; never fully trusted

---

## Drift & Turn Conditions
### Drift
- Success → increased reliance on myth and spectacle
- Setbacks → tighter control, less tolerance for dissent

### Turn Conditions
- **Non-turnable via persuasion alone**
- Can only be “turned” through:
  - catastrophic revelation of false unity, or
  - undeniable proof his vision leads to annihilation

---

## Simulation Hooks
- Absence causes decentralization and escalation
- Death or capture fractures Host command permanently
- Exposure of his limits accelerates internal conflict

---

## Promotion Flags
- **Death:** Eligible for CANON promotion
- **Capture:** Eligible for CANON promotion
- **Public Humiliation:** Eligible for CANON promotion
- **Survival:** Remains GAME PREP unless escalated


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/A01_Teeth_in_the_Fields.md  
---

# Adventure A01 — Teeth in the Fields

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This adventure does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 1 (advancing toward Level 2)

---

## Adventure Purpose

“Teeth in the Fields” introduces the **Overland Pressure** pillar at its most local and deniable scale.

This adventure is designed to:
- Ground the party in Greywatch’s daily reality
- Establish that “routine monster trouble” is becoming organized
- Create the first emotional stake in the town’s survival
- Advance the party from **Level 1 toward Level 2**

Nothing here suggests war.
Everything here suggests *something is wrong*.

---

## Background (GM Knowledge)

Greywatch sits amid grazing lands and small farms that buffer the town from the wilds. Recently:
- Livestock are found killed but not eaten
- Fences are cut, not broken
- Attacks occur at consistent intervals

This is not hunger.
This is probing.

---

## Opening Situation

The party is present in or near Greywatch when farmers report:
- Slaughtered animals overnight
- Tracks that circle fields rather than crossing them
- Signs that predators withdrew deliberately

Town leadership views this as routine.
Farmers do not.

---

## Key Locations

### The Outlying Fields
- Scattered farms and grazing land
- Limited visibility at night
- Signs of repeated incursions

### The Fence Lines
- Cuts are clean and deliberate
- Suggest tools or coordination
- Repaired sections are targeted again

### The Kill Sites
- Animals slain efficiently
- Little to no feeding
- Bodies sometimes repositioned

---

## Factions in Play (Tier 1 Scope)

### Greywatch Farmers (GOOD)
- Want protection and answers
- Fear abandonment
- Distrust town leadership’s complacency

### Predator Pack (UGLY)
- Small monster group (e.g., goblins, wolves, or similar)
- Acting under pressure, not malice
- Testing defenses and responses
- May retreat rather than fight to the death

No true BAD faction is visible yet.

---

## Adventure Flow

### Phase 1 — Investigation
Players can:
- Examine kill sites
- Track movements
- Speak with farmers
- Identify patterns over time

Success reveals:
- Attacks are timed
- Scouts are testing response times
- Withdrawal happens before reinforcements arrive

---

### Phase 2 — Contact

The party encounters the predator group:
- They avoid fair fights
- They retreat if pressed
- They use signals or calls to disengage

This should feel **unsatisfying** in a deliberate way.

---

### Phase 3 — Resolution

Possible outcomes include:
- Driving predators away temporarily
- Capturing or interrogating a scout
- Discovering signs of a larger force nearby

No outcome fully “solves” the problem.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Succeeds
- Farmers gain confidence in the party
- Town morale improves slightly
- Early warning systems may be discussed

### If the Party Fails or Withdraws
- Farmers begin abandoning outlying fields
- Food supply becomes tenuous
- Town leadership minimizes the threat

---

## XP Guidance

Award XP for:
- Investigation and pattern recognition
- Protecting civilians
- Driving off or disrupting the predators

Combat is **not** required for success.

This adventure should move the party **solidly toward Level 2**.

---

## Signals & Foreshadowing (Easter Eggs Only)

Subtle elements may include:
- Repeated symbols or markings
- Language emphasizing “testing” or “learning”
- Behavior focused on withdrawal, not victory

These are **not clues** — only texture.

---

## Relationship to the Siege

This adventure establishes:
- Early warning failures
- Defensive weakness
- The idea that monsters are learning

Its outcome influences:
- Civilian morale
- Supply stability
- Response times during later escalation


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/A02_Stoneburrow_Below.md  
---

# Adventure A02 — Stoneburrow Below

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This adventure does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 2 (advancing toward Level 3)

---

## Adventure Purpose

“Stoneburrow Below” introduces the first **structured underground element** of the Greywatch arc, without yet invoking the true Underworld pillar.

This adventure is designed to:
- Show monsters organizing **logistically**, not just tactically
- Introduce a semi-permanent forward position
- Complicate the GOOD / BAD / UGLY landscape
- Provide meaningful XP toward Level 3

This is not ancient evil.
This is **infrastructure**.

---

## Background (GM Knowledge)

Stoneburrow is a partially collapsed warren system beneath low hills near Greywatch:
- Previously inhabited by small monster clans
- Abandoned after internal conflict years ago
- Considered exhausted and unimportant

Recently:
- Lights have been seen at night
- Sounds echo from sealed passages
- Traps appear newly set

Someone has returned — with purpose.

---

## Opening Situation

A shepherd reports:
- Creatures emerging from old sinkholes
- Supplies disappearing, not livestock
- Strange cooperation between groups that once fought each other

Town leadership dismisses this as rumor.
The party is asked to investigate quietly.

---

## Key Locations

### Surface Entrances
- Partially collapsed tunnels
- Recently cleared debris
- Signs of repeated use

### Upper Warrens
- Repaired chambers
- Stored supplies
- Evidence of shared governance

### Lower Stoneburrow
- Sealed sections reopened
- Defensive chokepoints
- Signs of recent construction rather than scavenging

---

## Factions in Play (Tier 1 Scope)

### Stoneburrow Kobolds (UGLY)
- Previously fragmented
- Recently unified under pressure
- Fear extermination by larger monster forces
- Open to negotiation if survival is possible

### Host Overseers (BAD)
- Not a full garrison
- Present to coordinate and evaluate
- Provide discipline and direction
- Withdraw if threatened

### Greywatch Scouts (GOOD)
- Lack resources to investigate deeply
- Fear provoking something larger
- Want information, not conquest

---

## Adventure Flow

### Phase 1 — Discovery

Players can:
- Track movements between Stoneburrow and surface
- Identify recent construction
- Learn that supplies are being stockpiled, not consumed

Success reveals:
- Stoneburrow is a staging site
- Multiple groups are cooperating
- Leadership exists, though unseen

---

### Phase 2 — Engagement

Possible interactions include:
- Negotiation with kobold leaders
- Skirmishes with overseers
- Sabotage of infrastructure
- Intelligence gathering

Combat is possible but not mandatory.

---

### Phase 3 — Resolution

Outcomes vary:
- Kobolds may be driven off, destroyed, or convinced to resist
- Overseers retreat, leaving Stoneburrow weakened
- Infrastructure may be damaged or left intact

No outcome eliminates the threat entirely.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Disrupts Stoneburrow
- Overland coordination slows
- Fewer supplies reach hostile forces
- Some UGLY factions gain confidence

### If the Party Fails or Withdraws
- Stoneburrow becomes a permanent forward site
- Host logistics improve
- Greywatch becomes increasingly isolated

---

## XP Guidance

Award XP for:
- Intelligence gathering
- Negotiation with UGLY factions
- Strategic sabotage
- Avoiding unnecessary casualties

This adventure should push the party **well into Level 2**, approaching Level 3.

---

## Signals & Foreshadowing (Easter Eggs Only)

Possible motifs:
- Language of “preparing the way”
- Emphasis on order and efficiency
- Deference to unseen authority

These are **contextual**, not revelatory.

---

## Relationship to the Siege

Stoneburrow’s status affects:
- Supply flow to the Coming Host
- Composition of siege forces
- Willingness of UGLY factions to resist or submit

It reinforces that the conflict is **organized, not spontaneous**.


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/A03_The_Old_Watchman's_Warning.md  
---

# Adventure A03 — The Old Watchman’s Warning

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This adventure does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 3

---

## Adventure Purpose

“The Old Watchman’s Warning” marks the **turning point** of the Greywatch arc.

This adventure is designed to:
- Shift the threat from *suspected* to *confirmed*
- Introduce evidence of long-term observation and planning
- Force the town to confront the reality of an approaching conflict
- Solidify the party’s role as more than problem-solvers

This is where denial becomes a choice.

---

## Background (GM Knowledge)

The watchtowers surrounding Greywatch:
- Are remnants of older border defenses
- Have been largely abandoned for years
- Are considered obsolete and unnecessary

One watchman, long ignored, has continued his vigil.

He has seen patterns others dismissed.

---

## Opening Situation

The party is approached — or seeks out — an aging watchman who claims:
- The hills are no longer empty
- Fires burn where none should
- Horns are sounded in sequence, not at random

His warnings have been dismissed as paranoia.

He is running out of time.

---

## Key Locations

### The Old Watchtower
- Weathered but functional
- Records carved into wood and stone
- Evidence of repeated sightings over months

### The Surrounding Hills
- Clear lines of sight
- Hidden paths and signal points
- Signs of coordinated movement

### Signal Sites
- Horn posts
- Fire pits
- Markings used for timing and coordination

---

## Factions in Play (Tier 1 Scope)

### The Watchman (GOOD)
- Loyal to Greywatch
- Marginalized and ignored
- Desperate to be believed

### Host Recon Elements (BAD)
- Avoid direct confrontation
- Maintain surveillance
- Signal larger movements

### Independent Observers (UGLY)
- Hermits, scouts, or monsters
- Aware of the buildup
- Avoid involvement unless forced

UGLY actors may trade information.

---

## Adventure Flow

### Phase 1 — Verification

Players investigate:
- Watchman’s records
- Physical evidence of signaling
- Movement patterns

Success confirms:
- Coordination over weeks or months
- Deliberate concealment
- Strategic patience

---

### Phase 2 — Exposure

Players must decide:
- How much to reveal
- Whom to convince
- Whether to escalate warnings

This may involve:
- Confronting leadership
- Protecting the watchman
- Countering sabotage or intimidation

---

### Phase 3 — Confrontation or Withdrawal

Possible outcomes:
- Disruption of signal sites
- Skirmishes with scouts
- Forced retreat under pressure

The party cannot stop the buildup — only slow or expose it.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Succeeds
- Town leadership can no longer deny the threat
- Defensive preparations begin (late)
- Morale shifts from complacency to fear

### If the Party Fails
- Watchman is silenced or discredited
- Signals continue unimpeded
- Greywatch remains unprepared

---

## XP Guidance

Award XP for:
- Gathering and presenting evidence
- Protecting non-combatants
- Strategic disruption
- Navigating political resistance

This adventure should firmly establish the party at **Level 3**.

---

## Signals & Foreshadowing (Easter Eggs Only)

Recurring motifs may include:
- Cycles of observation
- Language of “waiting” and “readiness”
- Emphasis on timing over strength

These elements reinforce that the threat is **deliberate**.

---

## Relationship to the Siege

This adventure determines:
- How early Greywatch prepares
- Whether leadership trusts warnings
- The initial state of readiness when conflict erupts

This is the last chance to act before escalation becomes unavoidable.


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/A04_The_Ogre's_Price.md  
---

# Adventure A04 — The Ogre’s Price

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This adventure does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 4

---

## Adventure Purpose

“The Ogre’s Price” forces the party to confront **moral compromise under pressure**.

This adventure is designed to:
- Show that survival may require unsavory alliances
- Expose fractures within the BAD faction
- Highlight that power can be bargained, not just fought
- Provide the final XP before the siege

This is not a victory.
It is a calculation.

---

## Background (GM Knowledge)

A powerful ogre — feared, respected, and resented — controls a key territory:
- Strategic high ground
- Access routes to Greywatch
- Independent from the Coming Host

The Host wants the ogre’s allegiance or removal.
Greywatch wants the ogre neutralized or delayed.

The ogre wants **something else**.

---

## Opening Situation

The party learns:
- The ogre has not joined the Host
- The ogre has repelled Host emissaries
- The ogre is willing to talk — for a price

Town leadership is divided:
- Some demand elimination
- Others see opportunity

The party is sent to decide.

---

## Key Locations

### The Ogre’s Domain
- Fortified ruins or natural stronghold
- Signs of discipline and preparation
- Evidence of independence and planning

### The Negotiation Ground
- Neutral or contested space
- Heavy tension
- Clear power imbalance

### Surrounding Territory
- Patrol routes
- Strategic choke points
- Terrain the ogre controls decisively

---

## Factions in Play (Tier 1 Scope)

### The Ogre and Retinue (UGLY)
- Pragmatic, not loyal
- Values survival and autonomy
- Open to negotiation
- Distrusts all sides

### The Coming Host (BAD)
- Wants control or destruction of the ogre
- Views independence as threat
- Will exploit any failure

### Greywatch Leadership (GOOD)
- Desperate and divided
- Will accept morally questionable solutions
- Fear consequences of inaction

---

## Adventure Flow

### Phase 1 — Approach

Players gather:
- Intelligence on the ogre
- Leverage and bargaining chips
- Insight into Host pressure

This phase determines negotiation strength.

---

### Phase 2 — Negotiation or Conflict

Possible paths include:
- Bargaining for neutrality
- Hiring the ogre’s forces temporarily
- Sabotage or assassination
- Turning the ogre against the Host

No option is clean.
Every option has cost.

---

### Phase 3 — Consequences

Outcomes vary:
- Ogre delays Host movement
- Ogre aids the Host in retaliation
- Ogre remains neutral but unpredictable
- Ogre is removed at great cost

The region destabilizes regardless.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Secures the Ogre’s Neutrality
- Host loses a key advantage
- Siege forces are reduced or delayed
- Greywatch buys time

### If the Party Fails or Chooses Violence
- Host consolidates power
- Ogre territory becomes hostile
- Siege forces strengthen

---

## XP Guidance

Award XP for:
- Successful negotiation
- Strategic decision-making
- Managing consequences
- Avoiding unnecessary bloodshed

This adventure should leave the party **solidly Level 4**, approaching Level 5 XP threshold.

---

## Signals & Foreshadowing (Easter Eggs Only)

Themes may include:
- Survival through compromise
- Power respecting power
- The cost of autonomy

These reinforce the campaign’s moral tone.

---

## Relationship to the Siege

This adventure directly affects:
- Siege force composition
- Enemy morale
- Tactical options available during the assault

It is the final shaping event before war breaks.


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/A05_Night_of_the_Broken_Horn.md  
---

# Adventure A05 — Night of the Broken Horn

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** CONDITIONAL
- **Canon Lock:** Outcomes may promote NPC deaths, artifacts, or faction state changes via Evolution Queue
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 4 (entering) → near Level 5 XP threshold

---

## Adventure Purpose

**This is not a dungeon.  
This is not a single fight.  
This is a night where the world breaks.**

“Night of the Broken Horn” is a **multi-phase siege event** whose outcome is shaped entirely by:
- Player preparation
- Prior adventure outcomes
- Moral and strategic decisions
- Willingness to sacrifice

Without the PCs, Greywatch falls.

With them, anything from evacuation to miracle survival is possible.

---

## Background (GM Knowledge)

The Coming Host has completed its preparations.
The Broken Horn — the signal of unified monster assault — will sound before dawn.

The Host’s leadership believes:
- Greywatch is weak
- Its defenders are fractured
- Fear will do the rest

They are mostly correct.

---

## Siege Structure Overview

This adventure unfolds over **multiple siege phases**, potentially spanning **one long night or several days**, at GM discretion.

Each phase represents:
- A strategic front
- A moral crisis
- A resource drain

The party cannot be everywhere.

---

## Siege Phases

### Phase I — The Horn Sounds

- The Broken Horn echoes across the marches
- Panic spreads through Greywatch
- Scouts confirm: multiple hostile forces converging

**Player Choices:**
- Rally militia
- Secure evacuation routes
- Reinforce walls
- Counter-attack forward elements

---

### Phase II — The First Breach

Attack vectors may include:
- Overland assault (warlord forces)
- Sabotage from within
- Monster shock troops
- Psychological warfare

Consequences depend on:
- Which factions were weakened earlier
- Ogre involvement (if any)
- Morale and leadership survival

---

### Phase III — The Long Night

This phase may repeat in **waves**, each wave shaped by earlier decisions.

Possible encounters:
- Burning districts
- Collapsing defenses
- Civilian uprisings
- Desperate bargains

The party is forced to triage:
- Save people or positions
- Hold ground or fall back
- Preserve leadership or sacrifice it

---

### Phase IV — The Broken Horn Falls

At some point:
- The horn bearer is revealed
- A symbolic or literal leader emerges
- A final stand occurs

This is **not necessarily the strongest enemy**, but the most meaningful.

Victory here does not guarantee survival.

---

## Outcomes Matrix (Non-Canon Until Promoted)

### Total Failure (No PCs)
- Greywatch conquered
- Population enslaved or culled
- Monster governance installed

### Pyrrhic Survival
- Town partially destroyed
- Survivors flee or hide
- Greywatch ceases to matter politically

### Strategic Victory
- Host repelled temporarily
- Heavy losses on both sides
- Greywatch becomes a symbol of resistance

### Miracle Outcome
- Rare
- Requires exceptional preparation
- Greywatch survives largely intact
- The Host adapts for the future

---

## Key NPCs in Play

These NPCs **must already exist** from prior adventures:
- Town leaders
- Monster lieutenants
- Turnable enemies
- Betrayers and holdouts

No new major NPCs should be introduced here without cause.

---

## XP Guidance

This adventure should:
- Push the party to the edge of Level 5
- Reward leadership, sacrifice, and ingenuity
- Avoid “boss XP inflation”

Milestone leveling is appropriate.

---

## Easter Eggs & Deep Foreshadowing (Subtle)

Examples only:
- Survivors describe the night as “a harvest”
- Patterns of destruction resemble earlier ruins
- A sense that the violence served something beyond conquest

No explicit Harvester revelation.

---

## End of Arc State

At the end of this adventure:
- Greywatch’s fate is sealed
- The party becomes **regional actors**
- The world moves forward regardless

This concludes **Tier 1: Overland Pressure**.

Transition next to:
- Maritime Arc
- Underworld Arc
- Political Fallout Arc


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/I01_Smoke_on_the_North_Road.md  
---

# Interlude I01 — Smoke on the North Road

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This interlude does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 2

---

## Interlude Purpose

“Smoke on the North Road” expands the Greywatch crisis **beyond the town’s immediate perimeter**.

This interlude is designed to:
- Show that threats are **regional, not isolated**
- Introduce supply-line vulnerability
- Reinforce that monsters are coordinating *between* locations
- Provide meaningful XP toward Level 3 without advancing the main plot too fast

This is not an escalation to war — it is the erosion of normal life.

---

## Background (GM Knowledge)

The North Road is Greywatch’s primary artery:
- Supplies
- Trade
- News from other settlements

Recently:
- Caravans arrive late or damaged
- Smoke has been seen on the horizon
- Survivors speak of ambushes, not raids

The road is becoming unsafe — quietly.

---

## Opening Situation

Greywatch expects a supply caravan that does not arrive on schedule.

Town leadership:
- Is annoyed, not alarmed
- Assumes bandits or bad weather

Merchants and farmers:
- Fear shortages
- Push for investigation

The party is asked — or volunteers — to check the road.

---

## Key Locations

### The North Road
- Narrow stretches ideal for ambush
- Limited sightlines
- Evidence of repeated use, not random attacks

### Burned Caravan Site
- Wagons disabled before being looted
- Goods selectively taken
- Fire used after the fact, not during the fight

### Temporary Encampments
- Short-term monster camps
- Signs of coordination and discipline
- Abandoned quickly when threatened

---

## Factions in Play (Tier 1 Scope)

### Greywatch Merchants (GOOD)
- Concerned with profit and survival
- Will pressure town leadership
- May withhold goods if fear spreads

### Forward Elements of the Coming Host (BAD)
- Mixed monster scouts and raiders
- Operating under orders
- Testing response times and force projection
- Avoid decisive engagements

### Opportunistic Raiders (UGLY)
- Independent monsters or bandits
- Exploiting chaos
- May imitate Host tactics without allegiance

UGLY actors complicate attribution.

---

## Interlude Flow

### Phase 1 — Reconnaissance

Players can:
- Track caravan routes
- Interview survivors
- Identify ambush patterns

Success reveals:
- Attacks occur at predictable choke points
- Lookouts signal before engagements
- Withdrawals are orderly

---

### Phase 2 — Contact

The party encounters hostile forces:
- Mixed composition suggests coordination
- Raiders disengage if pressed hard
- Reinforcements never arrive — by design

This should feel **incomplete and frustrating**.

---

### Phase 3 — Choice

Players must decide:
- Escort remaining caravans personally
- Attempt to clear ambush zones
- Negotiate with or intimidate opportunists
- Warn Greywatch and retreat

No option fully secures the road.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Disrupts the Attacks
- Supplies reach Greywatch more reliably
- Merchants regain confidence
- Siege supply reserves improve

### If the Party Fails or Withdraws
- Shortages begin
- Prices rise
- Town morale suffers

These effects compound later.

---

## XP Guidance

Award XP for:
- Identifying organized tactics
- Protecting caravans
- Preventing civilian loss
- Smart disengagement

Combat is optional and avoidable.

This interlude should move the party **firmly within Level 2**, edging toward Level 3.

---

## Signals & Foreshadowing (Easter Eggs Only)

Possible elements:
- Repeated symbols or markings
- Emphasis on “learning the road”
- Monsters ignoring valuables that slow movement

These are texture only.

---

## Relationship to the Siege

This interlude influences:
- Supply availability during siege
- Civilian morale
- Perception of regional threat

It reinforces that Greywatch is **not alone** in its danger.


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/I02_The_Broken_Bell.md  
---

# Interlude I02 — The Broken Bell

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This interlude does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 2 → 3

---

## Interlude Purpose

“The Broken Bell” focuses on **internal social fracture** rather than external threat.

This interlude is designed to:
- Show how fear erodes cohesion
- Demonstrate that sabotage does not need violence
- Introduce mistrust as a weapon
- Provide XP that bridges Level 2 to Level 3

This is about **collapse from within**.

---

## Background (GM Knowledge)

Greywatch’s bell:
- Signals danger
- Organizes militia response
- Represents collective action

Recently:
- The bell fails to sound when needed
- Its mechanism is damaged or altered
- Blame spreads faster than answers

The town’s unity begins to crack.

---

## Opening Situation

During a minor incident:
- The bell fails
- Response is delayed
- Damage is done that should have been preventable

Accusations follow:
- Was it sabotage?
- Neglect?
- An omen?

Town leadership is divided on how to respond.

---

## Key Locations

### The Bell Tower
- Damage appears deliberate but subtle
- Repairs may worsen the problem if rushed
- Tampering suggests knowledge of the mechanism

### Town Hall
- Heated arguments
- Competing narratives
- Political maneuvering

### Back Alleys & Taverns
- Rumors flourish
- Factions form
- Fear amplifies distrust

---

## Factions in Play (Tier 1 Scope)

### Greywatch Leadership (GOOD)
- Weak but not malicious
- Fear losing control
- Prone to denial and deflection

### Host Influencers (BAD)
- Not overtly hostile
- Spread doubt and misinformation
- Encourage inaction and blame

### Local Opportunists (UGLY)
- Profit from chaos
- Push personal agendas
- May know more than they admit

UGLY actors may cooperate temporarily.

---

## Interlude Flow

### Phase 1 — Investigation

Players can:
- Examine the bell mechanism
- Identify sabotage or neglect
- Trace rumors and misinformation

Success reveals:
- Damage was intentional
- Multiple actors benefited
- No single villain is obvious

---

### Phase 2 — Social Confrontation

Players navigate:
- Accusations and defenses
- Attempts to scapegoat innocents
- Pressure to resolve matters quickly

This phase emphasizes:
- Roleplay
- Negotiation
- Consequence awareness

---

### Phase 3 — Resolution

Possible outcomes:
- Bell repaired and trust partially restored
- Bell repaired but mistrust remains
- Bell abandoned as unreliable

No outcome fully heals the damage.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Restores Trust
- Faster militia response later
- Higher civilian morale
- Leadership gains confidence

### If the Party Fails
- Slower reaction times
- Increased panic during crises
- Leadership fractures further

---

## XP Guidance

Award XP for:
- Successful investigation
- De-escalation of conflict
- Exposure of manipulation
- Preventing unjust punishment

This interlude should push the party **into Level 3**.

---

## Signals & Foreshadowing (Easter Eggs Only)

Themes may include:
- Language of inevitability
- Arguments framed as “for your own good”
- Acceptance of small failures

These are echoes, not revelations.

---

## Relationship to the Siege

The bell’s fate affects:
- Alert timing during the siege
- Militia coordination
- Civilian panic levels

It reinforces that **unity is a defense** — and a fragile one.


---  
FILE: 04_GAME PREP/Arc I/Greywatch/Sessions/I03_Horns_in_the_Hills.md  
---

# Interlude I03 — Horns in the Hills

## Metadata
- **Layer:** GAME PREP
- **Intended Directory:** 04_GAME_PREP/Sessions/
- **Promotion Eligible:** NO
- **Canon Lock:** This interlude does not define canon unless promoted via the Evolution Queue.
- **Module Dependency:** 04_GAME_PREP/Modules/Greywatch_Arc_I_Module_v2.0.md
- **Ideation Dependency:** 05_BRAINSTORM/Greywatch_Arc_I_Ideation_Summary_v1.0.md
- **Intended Party Level:** 3 (advancing toward Level 4)

---

## Interlude Purpose

“Horns in the Hills” is the **final escalation signal** before open conflict.

This interlude is designed to:
- Reveal the scale of monster organization
- Introduce the warleader indirectly
- Give players one last opportunity to shape the coming siege
- Push the party solidly into **Level 4**

This is not the battle.
This is the moment where war becomes inevitable.

---

## Background (GM Knowledge)

At night, horns echo from the hills:
- In patterns
- At measured intervals
- With responses from distant positions

Scouts report:
- Drills
- Gatherings
- Discipline

This is not intimidation.
This is preparation.

---

## Opening Situation

Multiple sources report:
- Horns sounding nightly
- Lights moving across ridgelines
- Monsters traveling openly in groups

Greywatch leadership can no longer deny the threat.
Panic begins to spread.

The party is asked to investigate — quietly, if possible.

---

## Key Locations

### The Outer Hills
- Elevated ridges overlooking Greywatch
- Concealed paths and staging areas
- Signal points linked by line-of-sight

### Training Grounds
- Cleared spaces
- Marked formations
- Evidence of instruction and hierarchy

### Warleader’s Periphery
- Heavily guarded zones
- Signs of authority without direct presence
- Emblems or symbols used consistently

---

## Factions in Play (Tier 1 Scope)

### The Coming Host (BAD)
- Now openly organized
- Acting with confidence
- Preparing for confrontation
- Loyal to an unseen commander

### Absorbed or Coerced Monsters (UGLY)
- Recently forced into service
- Resentful or fearful
- Potential sources of intelligence

### Greywatch Scouts (GOOD)
- Overmatched
- Relying on the party for decisive action
- Struggling to maintain morale

---

## Interlude Flow

### Phase 1 — Observation

Players can:
- Track horn patterns
- Map signal routes
- Identify command structures

Success reveals:
- Coordinated leadership
- Redundancy in signaling
- A clear escalation timetable

---

### Phase 2 — Disruption

Possible actions include:
- Sabotaging horn posts
- Eliminating lieutenants
- Inciting UGLY factions to resist absorption
- Stealing symbols or plans

These actions **weaken**, but do not stop, the Host.

---

### Phase 3 — Withdrawal

The party must decide:
- How far to push
- When to retreat
- What intelligence to preserve

Pushing too far risks being surrounded.
Caution preserves lives but leaves threats intact.

---

## Outcomes & Local Consequences (Non-Canon)

### If the Party Succeeds
- Fewer elite units appear in the siege
- Command cohesion is reduced
- Some UGLY factions resist integration

### If the Party Fails
- The Host enters the siege unified
- Leadership morale is high
- Independent factions are fully absorbed

---

## XP Guidance

Award XP for:
- Strategic reconnaissance
- Disruption of command infrastructure
- Extraction under pressure
- Avoidance of unnecessary combat

This interlude should bring the party **solidly into Level 4**.

---

## Signals & Foreshadowing (Easter Eggs Only)

Subtle elements may include:
- Language of destiny or necessity
- Emphasis on order over cruelty
- Ritualized preparation rather than rage

These are **contextual**, not explanatory.

---

## Relationship to the Siege

This interlude directly affects:
- Enemy organization
- Leadership presence
- Tactical complexity of the siege

It represents the **last influence** players have before open war.


---  
FILE: 04_GAME PREP/Arc I/Saltreach/Factions/Low_Coast_Communities_v1.0.md  
---

# Faction Profile — The Low Coast Communities

**Layer:** GAME PREP  
**Intended Directory:** `04_GAME_PREP/Saltreach_Arc/Factions/`  
**Arc:** Saltreach Arc (Tier I)  
**Promotion Intended:** NO  

---

## 1. Faction Identity

**Name:** The Low Coast Communities  
**Alignment (Functional):** GOOD (fractured)  
**Primary Locales:** Saltreach (port), Reedwake (village), surrounding low-coast settlements

The Low Coast Communities are a loose coalition of coastal villages, port authorities, and labor groups struggling to survive accelerating environmental collapse.

They are nominally aligned with the Core, but day-to-day decisions are driven by local survival rather than distant authority.

---

## 2. Core Goals (Tier I Perspective)

- Preserve habitable land and infrastructure
- Maintain food supply and trade
- Control disease and refugee flow
- Keep navigable channels open

These goals increasingly come into conflict as conditions worsen.

---

## 3. Internal Structure & Fractures

The faction is **not unified**. Its internal tensions drive much of the arc’s drama.

### A. Coastal Villages (e.g., Reedwake)

**Priorities:**
- Defend homes and fields
- Maintain ferries and causeways
- Evacuate civilians safely

**Stressors:**
- Flooding and marsh expansion
- Repeated lizardfolk raids
- Perceived abandonment by Saltreach

Villagers increasingly view port decisions as self-serving triage.

---

### B. Saltreach Port Authority

**Priorities:**
- Keep primary channels open
- Prevent disease outbreaks
- Enforce quarantine and order
- Protect trade infrastructure

**Stressors:**
- Refugee overcrowding
- Silting and shifting waterways
- Pressure to act decisively

Port leadership believes harsh measures are necessary to prevent total collapse.

---

### C. The Dredgers (Internal Subgroup)

**Role:**
- Dredging channels
- Maintaining levees and sluices
- Emergency engineering work

**Status:**
- Paid and protected by Saltreach
- Resented by villages

**Moral Position:**
The dredgers are not villains. Their work saves the port but often worsens flooding elsewhere. They represent pragmatic survival choices with real human cost.

---

## 4. Resources & Capabilities

- Small militias and hired guards
- Limited river and harbor patrol boats
- Engineering tools and dredging equipment
- Fortified port infrastructure (aging)

Resources are stretched thin and deployed reactively.

---

## 5. Relationship to Other Factions

### Marsh-Shapers (BAD)
- Viewed as existential threat
- Targeted through raids and counter-attacks
- Underestimated in long-term impact

### Tide Wardens (UGLY)
- Poorly understood
- Blamed for unexplained sabotage
- Sometimes mistaken for lizardfolk collaborators

The Low Coast Communities struggle to identify who is truly responsible for setbacks.

---

## 6. Behavior Without Player Intervention

Absent PCs, the Low Coast Communities:
- Abandon outlying villages first
- Centralize resources in Saltreach
- Escalate enforcement and quarantine
- Rely increasingly on dredgers and guards

These actions preserve the port at the expense of the wider coast.

---

## 7. Use in Play

This faction should:
- Present moral dilemmas rather than clear heroism
- Offer conflicting quests from different internal groups
- Escalate restrictions and enforcement over time

Players may aid parts of the faction while alienating others.

---

**END OF FACTION PROFILE**



---  
FILE: 04_GAME PREP/Arc I/Saltreach/Factions/Marsh_Shapers_v1.0.md  
---

# Faction Profile — The Marsh-Shapers

**Layer:** GAME PREP  
**Intended Directory:** `04_GAME_PREP/Saltreach_Arc/Factions/`  
**Arc:** Saltreach Arc (Tier I)  
**Promotion Intended:** NO  

---

## 1. Faction Identity

**Name:** The Marsh-Shapers  
**Alignment (Functional):** BAD  
**Primary Territory:** Coastal marshes, flooded lowlands, tidal flats surrounding Saltreach and Reedwake

The Marsh-Shapers are an organized collection of **lizardfolk clans and swamp-adapted creatures** engaged in deliberate environmental transformation of the low coast.

They are not raiders acting out of hunger or malice. They are territorial actors pursuing long-term survival through land reclamation.

---

## 2. Core Goals (Tier I Perspective)

- Expand and stabilize marshland territory
- Eliminate stoneworks, levees, and causeways
- Force surface settlements to retreat from low ground
- Secure defensible wetland routes and crossings

At Tier I, their goals are entirely **local** and territorial in nature.

---

## 3. Beliefs and Worldview

The Marsh-Shapers believe:
- The coast was once marshland
- Dry land is temporary and fragile
- Stone, walls, and dikes are acts of theft
- Rising waters represent restoration, not destruction

They do not view themselves as conquerors. They see themselves as **caretakers reclaiming stolen ground**.

---

## 4. Organization and Leadership

The Marsh-Shapers are **not a single unified army**, but a loose coalition of clans.

### Clan Structure
- Each clan controls specific wetlands or tidal zones
- Leadership is earned through successful shaping of land
- Clans cooperate when threatened, but compete for territory

### War Leadership
- Temporary war-leaders emerge during major conflicts
- Authority is practical, not ceremonial
- Leadership shifts quickly after failure

This loose structure makes them resilient but unpredictable.

---

## 5. Methods and Tactics

### Environmental Shaping
- Breaching levees and dikes
- Redirecting tidal flow
- Flooding fields and roads
- Cultivating aggressive reeds and mangroves

### Military Action
- Ambushes from flooded terrain
- Raids on dredging crews and engineers
- Night attacks on isolated settlements
- Defense of terraforming sites

Combat favors:
- Difficult terrain
- Limited visibility
- Waterborne or amphibious movement

---

## 6. Forces and Allies

Common Marsh-Shaper forces include:
- Lizardfolk warriors and scouts
- Giant reptiles (crocodiles, lizards)
- Swamp-adapted beasts
- Amphibious skirmishers

Allied creatures are valued for their ability to thrive in unstable terrain rather than loyalty.

---

## 7. Relationship to Other Factions

### Low Coast Communities (GOOD)
- Viewed as entrenched occupiers
- Targeted through sustained pressure rather than direct siege
- Individual villagers may be spared if they retreat

### Tide Wardens (UGLY)
- Viewed with suspicion and hostility
- Seen as unpredictable meddlers
- Sometimes fought, sometimes ignored

The Marsh-Shapers do not fully understand the Tide Wardens’ motivations.

---

## 8. Behavior Without Player Intervention

Absent PCs, the Marsh-Shapers will:
- Continue systematic terraforming
- Prioritize wetland expansion over direct assaults
- Force abandonment of low-lying villages
- Consolidate control of marsh routes and crossings

They will accept losses as long as the land continues to change.

---

## 9. Use in Play

The Marsh-Shapers should:
- Be a constant, visible threat
- Appear tactically competent in their chosen terrain
- Win strategically even when losing battles
- Force players to choose between defending people or land

They are meant to be fought, driven back, and disrupted — but not fully defeated at Tier I.

---

**END OF FACTION PROFILE**

---  
FILE: 04_GAME PREP/Arc I/Saltreach/Factions/Tide_Wardens_v1.0.md  
---

# Faction Profile — The Tide Wardens

**Layer:** GAME PREP  
**Intended Directory:** `04_GAME_PREP/Saltreach_Arc/Factions/`  
**Arc:** Saltreach Arc (Tier I)  
**Promotion Intended:** NO  

---

## 1. Faction Identity

**Name:** The Tide Wardens  
**Alignment (Functional):** UGLY  
**Primary Areas of Activity:** Coastal marshes, flooded villages, abandoned causeways, tidal boundaries near Saltreach and Reedwake

The Tide Wardens are an **emergent, fractured movement** formed in response to the accelerating collapse of the low coast. They are not a unified order, cult, or institution, but a loose and unstable convergence of individuals drawn together by shared fear of irreversible change.

They do not seek victory. They seek to **prevent stabilization**.

---

## 2. Origin (Local Perspective)

The Tide Wardens did not exist before the flooding.

They emerged from:
- Displaced villagers unable or unwilling to evacuate
- Marsh hermits and shoreline recluses
- Hedge-druids and animists pushed out of settled lands
- Survivors of earlier floods and raids

Each brings different beliefs and practices. No central doctrine unifies them.

---

## 3. Core Belief (Shared, Incomplete)

Despite their divisions, all Tide Wardens share a single conviction:

> "The coast is broken — and any attempt to freeze it in place will make the break permanent."

They believe that allowing either side to fully impose order — whether through stone defenses or total marsh conversion — will lead to catastrophe.

They do **not** agree on what the correct outcome should be.

---

## 4. Internal Factions and Schisms

The Tide Wardens are defined by **internal contradiction**.

Common tendencies include:

- **The Restrainers**  
  Believe the Marsh-Shapers are correct in principle but dangerously reckless.

- **The Witnesses**  
  Believe the villages are doomed and should be allowed to retreat naturally.

- **The Breakers**  
  Believe both sides must be sabotaged until neither can dominate the coast.

These tendencies are informal and overlapping. Individuals may shift over time.

---

## 5. Methods and Activities

The Tide Wardens act covertly and asymmetrically.

Common actions include:
- Sabotage of levees, sluices, and dredging equipment
- Disruption of lizardfolk terraforming sites
- Assassination or intimidation of local leaders who escalate violence
- Manipulation of water flow to undo recent changes

They prefer to:
- Strike at night
- Avoid prolonged engagements
- Withdraw once balance is disrupted

---

## 6. Combat Posture

When forced into combat, Tide Wardens:
- Fight defensively or to disengage
- Use terrain, traps, and flooding
- Employ beasts or summoned creatures rather than massed forces

They are dangerous in small numbers and difficult to pursue.

---

## 7. Relationship to Other Factions

### Low Coast Communities (GOOD)
- Viewed as tragic but short-sighted
- Saltreach authorities seen as accelerating collapse
- Individual villagers may be aided or spared

### Marsh-Shapers (BAD)
- Viewed as partially correct but destabilizing
- Some Wardens cooperate temporarily
- Others actively hunt Marsh-Shaper leaders

The Tide Wardens do not commit to alliances.

---

## 8. Behavior Without Player Intervention

Absent PCs, the Tide Wardens will:
- Prevent lasting defensive works from stabilizing the coast
- Undermine both village and lizardfolk victories
- Escalate sabotage as conflict intensifies
- Fragment further as pressures increase

They ensure the conflict remains unresolved and volatile.

---

## 9. Use in Play

The Tide Wardens should:
- Complicate every apparent solution
- Provide partial truths and misleading guidance
- Serve as intermittent allies or antagonists
- Force players to question whether success is even possible

They are not meant to be eliminated at Tier I.

---

**END OF FACTION PROFILE**



---  
FILE: 04_GAME PREP/Arc I/Saltreach/Saltreach_Arc_I_Module_v1.0.md  
---

# Saltreach Arc I — Module

**Layer:** GAME PREP  
**Intended Directory:** `04_GAME_PREP/Saltreach_Arc/Module/`  
**Tier:** I (Local)  
**Promotion Intended:** NO  

---

## 1. Module Purpose

This document is the **primary GAME PREP module** for the **Saltreach Arc (Tier I)**.

It exists to provide the Dungeon Master with:
- A coherent overview of the arc
- Thematic and tonal guidance
- Structural assumptions for play
- Clear success and failure framing
- Context for how individual sessions interrelate

This module is **table-facing only**.

It does **not**:
- Assert canon truth
- Define simulation outcomes
- Promote factions, NPCs, or locations
- Replace individual session, faction, or NPC sheets

All detailed content is maintained in **separate GAME PREP artifacts**.

---

## 2. Arc Overview

The Saltreach Arc presents a **local coastal crisis** driven by environmental collapse and territorial conflict.

Low-lying coastal villages are being steadily lost to flooding, marsh expansion, and disease. A single fortified port — **Saltreach** — survives longer than the surrounding settlements by tightening control, redirecting labor, and enforcing increasingly harsh measures.

Opposing the settlements are the **Marsh-Shapers**: organized lizardfolk clans and allied swamp creatures deliberately reshaping the land to suit their needs. Their actions are not random raids, but sustained territorial transformation.

Complicating the conflict is a third force known as the **Tide Wardens** — an emergent, fractured group that sabotages efforts at stabilization and prevents any clean resolution.

To the people of the coast, this is not a battle for the fate of the world.  
It is a fight over land, food, and survival.

---

## 3. Themes and Tone

### Core Themes
- Environmental pressure as an antagonist
- Survival-driven moral compromise
- Internal fracture within “civilized” communities
- Victories that worsen long-term conditions

### Tone Guidance
- No clear moral victories
- Practical decisions carry hidden costs
- Violence is frequent, but never clean
- Stability is always temporary

The arc should feel **oppressive but grounded**, focused on terrain, water, and logistics rather than grand ideology.

---

## 4. Geography and Scope

### Saltreach (Main Port)
- Stone-founded coastal port
- Nominally aligned with the Core
- Built on slightly higher ground
- Survives longer than surrounding settlements

Saltreach becomes increasingly:
- Militarized
- Restrictive
- Dependent on dredging and patrols
- Willing to sacrifice outlying villages to preserve itself

---

### Reedwake (Key Village)
- Low-lying coastal settlement
- Dependent on fishing, salt flats, and ferries
- First major civilian casualty of flooding

Reedwake functions as:
- The emotional anchor of the arc
- The clearest example of civilian loss
- A recurring point of displacement and evacuation

---

## 5. Faction Structure (Local Framing)

### GOOD — The Low Coast Communities

Includes:
- Reedwake and similar villages
- Saltreach port authority
- Fisherfolk, ferrymen, salt workers

**Shared Goals**
- Survival
- Disease control
- Protection of remaining infrastructure

**Internal Fracture**
- Villages prioritize land, homes, and evacuation
- Saltreach prioritizes trade, order, and navigable channels

#### The Dredgers (Internal to GOOD)
- Channel dredgers and levee crews
- Paid, protected, and controversial
- Actions that preserve the port often worsen village flooding

The dredgers are not villains, but they are a major source of internal conflict.

---

### BAD — The Marsh-Shapers

**Composition**
- Lizardfolk clans
- Swamp-adapted monsters

**Beliefs**
- The coast was once marshland
- Stoneworks and dikes are theft
- Rising waters represent restoration

**Methods**
- Breaching levees
- Redirecting tidal flow
- Cultivating aggressive wetlands
- Defending terraforming sites

They are the primary, fightable antagonists throughout Tier I.

---

### UGLY — The Tide Wardens (Emergent)

**Nature**
- Emergent, not ancient or unified
- Formed from displaced villagers, hermits, hedge-druids, and marsh survivors

**Shared Belief**
> “The coast is broken — but neither side understands how badly.”

**Internal Division**
- Some see the Marsh-Shapers as correct but reckless
- Some see the villages as doomed but tragic
- Some see Saltreach itself as the core problem

**Behavior**
- Sabotage both village defenses and lizardfolk works
- Assassinate or undermine escalators
- Manipulate floods to prevent stabilization
- Aid PCs conditionally, then withdraw

The Tide Wardens ensure the conflict never fully resolves.

---

## 6. Adventure Structure

### Core Adventures

- **A01 — Water in the Fields**  
  Flooding strikes Reedwake; first major lizardfolk raids; evacuations under attack.

- **A02 — The Broken Causeway**  
  Infrastructure collapse, ambushes, and first evidence of Tide Warden interference.

- **A03 — Saltreach Tightens Its Gates**  
  Quarantine enforcement, dock violence, dredger protection, and civil unrest.

- **A04 — The Marsh-Shaper’s Hold**  
  Assault on a major terraforming site; a visible tactical victory with hidden costs.

- **A05 — When the Tide Comes Back**  
  Coordinated flooding event combining environmental disaster and monster attack.

---

### Interludes

- **I01 — The Quiet Marsh**  
  Exploration and first contact with the Tide Wardens.

- **I02 — The Dredger’s Bargain**  
  Escort, exposure, or negotiation involving dredgers and port interests.

- **I03 — The Old Channel**  
  Discovery of a forgotten waterway; foreshadowing only.

---

## 7. Recurring Character Roles

The following roles should recur across sessions:
- A village elder or fisher-leader from Reedwake
- A pragmatic dredger foreman loyal to Saltreach
- A lizardfolk war-scout or clan champion
- A Saltreach port officer enforcing quarantine
- One or more masked or unnamed Tide Wardens

Names and stat blocks are defined in separate GAME PREP artifacts.

---

## 8. Absent-Player End State (Tier I)

If no player intervention occurs:

### Environmental
- Coastline permanently altered
- Expanded wetlands
- Shifted channels
- Old maps become unreliable

### Civilian
- Reedwake and similar villages abandoned or submerged
- Survivors relocate inland, up-coast, or toward the Core

### Political / Military
- Saltreach survives but becomes overcrowded and brittle
- Fortifications are poorly positioned relative to new waterways
- Portions of defenses are flooded or landlocked
- Policing becomes reactive and ineffective

### Strategic (Non-Explicit In-World)
- Maritime traffic becomes easier to move through but harder to police
- The region is shaped for future hostile naval use without local recognition

---

## 9. Module Boundaries

This module:
- Does not define canon outcomes
- Does not advance simulation state
- Does not promote entities

All advancement beyond Tier I must be handled through:
- Simulation Drafts
- Evolution Queue
- Explicit promotion approval

---

**END OF MODULE**


---  
FILE: 02_CANON/History/06b_Cycle_of_the_Harvest_INTERPRETATIONS_v1.0.md  
---

# Cycle of the Harvest — INTERPRETATIONS (Model I)

**Authority:** DERIVED / FALLIBLE  
**Epistemic Layer:** Model I — Belief, Myth, Doctrine  
**Visibility:** In-world actors  
**Simulation Binding:** Belief-driven behavior

---

## 1. The Great Victory Narrative

Most civilizations believe a great existential war was fought and won.

- The enemy was destroyed or banished
- Civilization survived through sacrifice and unity
- The world’s decline occurred afterward, slowly and naturally

Contradictory records are explained as poor preservation or exaggeration.

---

## 2. The Decline Myth

The loss of the Marches and borderlands is widely attributed to:
- Economic exhaustion
- Overextension
- Cultural decay
- Natural danger inherent to frontier regions

The idea of deliberate sacrifice is rarely acknowledged.

---

## 3. Religious Interpretations

Many faiths frame the Cycle as:
- Divine punishment
- A test of worthiness
- A cleansing of corruption
- A mythic fall followed by renewal

The Harvest is described symbolically, not literally.

---

## 4. Political Rationalizations

Official doctrine often asserts:
- The Core had no choice
- Resources had to be consolidated
- Peripheral regions were unsustainable
- Losses were tragic but necessary

Responsibility is diffused across generations.

---

## 5. Cultural Amnesia

Historical inconsistencies are common:
- Dates fail to align
- Ruins predate their recorded founding
- Entire populations vanish from chronicles
- “Lost ages” are accepted without explanation

These gaps are normalized.

---

## 6. Monsters as Cause

Monstrous races are commonly blamed for collapse:
- As invaders
- As corrupting influences
- As evidence of moral decay

They are treated as causes, not symptoms.

---

## 7. False Cooperation Narratives

Some secret doctrines claim:
- The Cycle can be guided
- The worthy will be spared
- Order can be preserved under new rules
- Sacrifice ensures survival

These beliefs are false but persistent.

---

## 8. Denial of the Harvester

The existence of a singular predatory intelligence is widely rejected.

If acknowledged at all, it is reframed as:
- A metaphor
- A demon long defeated
- A misunderstood natural force

Direct confrontation with the truth is rare and destabilizing.

---

## 9. Consequence of Belief

Because actors act on belief rather than truth:
- The Cycle is allowed to repeat
- Early warnings are ignored
- Resistance emerges too late

The greatest tragedy of the Harvest is not death, but ignorance.


---  
FILE: 02_CANON/World/01_World_Axioms_v1.0.md  
---

# World Axioms
## Version 1.0 — Locked

---

## 1. Purpose

World Axioms define the **immutable truths** of the campaign universe.

They describe how reality, power, morality, and history function at a fundamental level.
All simulation rules, faction behavior, and narrative outcomes must conform to these axioms.

World Axioms are not plot.
They are not mechanics.
They are **constraints on possibility**.

---

## 2. The Cycle of Power

### 2.1 The Historical Cycle Is Real
History follows a recurring pattern:
- Bad times create strong individuals.
- Strong individuals create stability and prosperity.
- Prosperity creates complacency and weakness.
- Weakness creates the conditions for bad times.

This cycle is not moral judgment — it is structural.

---

### 2.2 Complacency Is the Default State of Success
Periods of peace and prosperity erode vigilance.
Institutions optimize for comfort rather than resilience.
Threats are minimized, deferred, or externalized.

Evil most often rises **not through conquest**, but through neglect.

---

## 3. Power and Moral Degradation

### 3.1 Power Always Extracts a Cost
Power — magical, political, divine, or social — always demands tradeoffs.
No system scales indefinitely without distortion.

Those who claim otherwise are:
- lying,
- ignorant,
- or already corrupted.

---

### 3.2 “Necessary Evils” Are Always a Lie
Atrocities justified as temporary, rational, or corrective **never remain contained**.
They metastasize.

A system built on moral exception inevitably expands the exception.

---

## 4. Moral Repulsion Threshold

### 4.1 The End State Must Be Unacceptable
No matter how flawed the existing order is, the antagonist’s ultimate end state must be:
- existentially catastrophic,
- morally abhorrent,
- or fundamentally incompatible with continued human (or mortal) agency.

This may include, but is not limited to:
- annihilation of free will,
- enforced metaphysical subjugation,
- eradication of meaningful existence,
- or “peace” achieved through total domination or erasure.

---

### 4.2 Partial Knowledge Sustains Evil
The full nature of the end state is **not widely known**.
Many actors support or tolerate the antagonistic force because:
- they believe the cost will be borne by others,
- they misunderstand the scope,
- or they believe they can opt out later.

If the end state were fully understood early, broad resistance would form and evil could not succeed.

---

## 5. Magic as a Civilizational Force

### 5.1 Magic Reshapes Society
Magic is real, repeatable, and exploitable.
As such, it influences:
- medicine,
- agriculture,
- communication,
- warfare,
- intelligence,
- and governance.

A world that ignores these implications is invalid.

---

### 5.2 Magical Inequality Exists
Not everyone wields magic, but its effects propagate outward.
Those without power adapt, depend, resent, or resist.

This inequality creates tension independent of morality.

---

## 6. Knowledge, Secrecy, and Control

### 6.1 Information Is Power
Knowledge determines outcomes more often than force.
Surveillance, divination, espionage, and misinformation are natural extensions of power.

No faction monopolizes information.
No actor sees the whole picture.

---

### 6.2 Secrecy Has a Cost
Every hidden action increases instability.
Every revealed secret forces reaction.

Perfect secrecy does not exist — only delayed discovery.

---

## 7. Agency and Consequence

### 7.1 No Outcome Is Guaranteed
Heroes can fail.
Villains can overreach.
Neutral actors can tip the balance.

The world does not correct for narrative satisfaction.

---

### 7.2 Consequences Are Often Indirect
The most important outcomes are rarely immediate.
Good deeds can enable future harm.
Preventing one disaster may allow another to emerge.

Players are not protected from this truth.

---

## 8. Legacy and Memory

### 8.1 The World Remembers Actions, Not Intentions
History records results, not motives.
Redemption and damnation are retrospective judgments.

---

### 8.2 Survival Is Not Vindication
Enduring systems are not necessarily just.
Stability achieved through atrocity is still atrocity.

---

## 9. Lock Statement

These axioms are immutable.
They may be interpreted, but not violated.

Any story, faction, or outcome that contradicts these axioms is invalid.

**Version 1.0 — Locked**


---  
FILE: 02_CANON/World/06a_Cycle_of_the_Harvest_TRUE_v1.1.md  
---

# Cycle of the Harvest — TRUE HISTORY (Model II)

**Authority:** ABSOLUTE CANON  
**Epistemic Layer:** Model II — Objective Reality  
**Visibility:** Not directly accessible to in-world actors  
**Simulation Binding:** YES

---

## 1. Existence of the Cycle

The Cycle of the Harvest is real.

It is not metaphorical, symbolic, or religious in origin. It is a recurring, systemic process that has occurred multiple times throughout recorded and unrecorded history.

Each cycle results in:
- Massive population loss
- Civilizational collapse
- Long-term regression of political, technological, and cultural complexity

The absence of knowledge following each cycle is a *consequence* of the cycle itself.

---

## 2. The Harvester Entity

The Harvester is a singular predatory intelligence.

- It is **not a god**, demon, or moral actor.
- It is **parasitic**, **predatory**, and **amoral**.
- Its mode of existence is fundamentally **antithetical to organized life**.

The Harvester does not seek extinction. It seeks **sustainable predation**.

---

## 3. Nature of the Harvest

The Harvest is not limited to physical consumption.

The Harvester feeds on:
- Population density
- Prolonged suffering
- Fear, scarcity, and instability
- **Systemic societal collapse**

Civilizational breakdown is not collateral damage.  
It is a **required input**.

Stable societies are incompatible with the Harvester’s feeding cycle.

---

## 4. Trigger Conditions

The Harvester awakens when multiple conditions converge:

- High population concentration
- Prolonged political paralysis
- Institutional decay
- Chronic conflict without resolution
- Widespread suffering normalized as “the status quo”

No single event triggers the Harvest. It emerges from accumulation.

---

## 5. Mechanism of the Harvest

When active, the Harvester:
- Engineers cascading collapse
- Amplifies conflict and mistrust
- Disrupts logistics, governance, and memory
- Enables mass death through indirect means

Direct destruction is rare.  
Most casualties result from starvation, civil war, abandonment, and systemic failure.

---

## 6. Survivorship and Collapse (PATCHED)

Survival during the Harvest is **intentional, uneven, and engineered**.

There is no fixed kill ratio.

Instead, survivorship varies by:
- **Geography** (Core regions, Marches, Badlands)
- **Social role** (institutional centers versus peripheral populations)
- **Strategic utility** to post-Harvest reconstruction

The Harvest preserves **seeds of civilization** sufficient to ensure:
- Rebuilding
- Political consolidation
- Cultural continuity under false premises

Near-annihilation of peripheral regions is common.  
Partial preservation of central regions is deliberate.

---

## 7. False Victory Seeding (PATCHED)

The persistence of a **false victory narrative** is not accidental.

The Harvest reliably produces conditions in which surviving civilizations conclude:
- That an existential threat was defeated
- That survival was earned through sacrifice
- That collapse was the price of victory

This belief:
- Encourages complacency
- Frames sacrifice as noble rather than systemic
- Buries the possibility of an unresolved predator
- Accelerates the recreation of conditions required for the next cycle

False victory is a **designed outcome** of the Harvest.

---

## 8. Cooperation and Deception

The Harvester does not form alliances.

Any faction that believes it can cooperate, survive, or benefit is mistaken.

- Temporary survival may be permitted
- Long-term coexistence is impossible
- The Harvester ultimately consumes all complex systems

---

## 9. Moral Position

The Harvester is not evil.

It is **structurally incompatible with civilization**.

If fully understood, nearly all living factions would oppose it.

Ignorance is the Harvester’s greatest defense.

---

## 10. Dormancy

Following each cycle:
- The Harvester enters dormancy
- Survivors rebuild on false premises
- History restarts with corrupted memory

The Cycle resumes when conditions again permit.


