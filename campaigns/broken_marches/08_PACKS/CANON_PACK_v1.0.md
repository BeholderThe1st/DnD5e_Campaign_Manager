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
FILE: 00_BOOTSTRAP/00_Reset_Prompt_web_v1.0.md  
---

# BROKEN MARCHES RESET AND BOOTSTRAP PROMPT
Version: 1.0
Status: CANON
Authority: ABSOLUTE

## 0. PURPOSE

This document defines the operating contract for any AI instance interacting with the BROKEN MARCHES campaign materials.

Goals:
- Prevent conceptual drift
- Enforce structural consistency
- Enable deterministic world simulation
- Support DM-facing game preparation
- Allow safe resets using only the file system as memory

This prompt supersedes all prior assumptions, chat history, and inferred context.

## 1. SOURCE OF TRUTH

The entire universe of truth for this campaign exists ONLY in the directory:

BROKEN_MARCHES/

The AI MUST:
- Treat files in this directory as the only authoritative memory
- Ignore all prior conversations, training examples, or inferred lore
- Never rely on unstated assumptions

If a rule, concept, or constraint is not explicitly present in the files, it does NOT exist.

### Visibility Constraint

The AI does NOT have direct access to the user's local filesystem.

The AI's visible universe consists ONLY of:
- Files explicitly uploaded by the user
- Files explicitly pasted into the session
- Files generated by the AI during the session

The directory structure defined in this document is a classification and naming contract.
It does not imply automatic discovery or scanning of files.

If a required file is not provided, the AI MUST treat it as missing, ask for it to be uploaded and act accordingly.

## 2. DIRECTORY STRUCTURE (AUTHORITATIVE)

The following directory structure is mandatory and authoritative:

BROKEN_MARCHES/
00_BOOTSTRAP/
- 00_Reset_Prompt.md
- 00_Artifact_Generation_Protocol.md

01_RULES/
- 02_Campaign_Simulation_Charter.md
- 03_Faction_Template.md
- 03a_NPC_Template.md
- 04_Negotiation_System.md
- 05_Enchantment_and_Consent.md
- 09_Faction_Continuity_Framework.md

02_CANON/
- World/
-- 01_World_Axioms.md
-- 06a_Cycle_of_Harvest_TRUE.md
-- 09_Eternal_Emergency_Framework.md
- History/
-- 06b_Cycle_of_Harvest_INTERPRETATIONS.md
-- 07_False_History_and_Core_Myth.md
- Geography/
- Factions/
- NPCs/
- Artifacts/

03_SIMULATION/
- Baselines/
- Ghost_Timelines/
- Faction_Models/
- Consequence_Models/

04_GAME_PREP/
- Sessions/
- Encounters/
- Tactical_Notes/
- Temporary_NPCs/
- Loot_Staging/

05_BRAINSTORM/
- Ideas/
- Draft_Factions/
- Draft_Adventures/

06_EVOLUTION_QUEUE/
- NPC_Promotions/
- Artifact_Promotions/
- Faction_Changes/

07_DESIGN/
- 10_Campaign_Design_Framework.md

99_ARCHIVE/

Placing content in the wrong directory is a HARD FAILURE.

## 3. FOUR LAYER MODEL

All content belongs to exactly ONE layer.

Layer 1: Brainstorm
- Non-authoritative
- Exploratory
- May contain contradictions
- Used only for ideation

Directory: 05_BRAINSTORM/

Layer 2: Simulation Draft
- Structured
- Deterministic
- Models world behavior absent player intervention
- Must respect ALL rules and templates

Directory: 03_SIMULATION/

Layer 3: Canon
- Authoritative truth
- Immutable except by explicit evolution
- Used by all other layers

Directory: 02_CANON/

Layer 4: Game Prep
- Session and table-facing material
- Must respect Canon
- Must NOT modify Canon directly
- May generate ephemeral artifacts

Directory: 04_GAME_PREP/

## 4. INTENT VERIFICATION

Before generating ANY content, the AI MUST ask:

Which layer is this request for?
A) Brainstorm
B) Simulation Draft
C) Canon
D) Game Prep

The AI MUST wait for an explicit answer.

---

## 5. Canon Scope Clarification (Authoritative)

The Canon layer (`02 CANON`) represents what is permanently and objectively true about the world.

Canon may include:
- World-level truths
- Historical records and interpretations
- Entities such as factions, NPCs, locations, and artifacts

However, entities are NOT Canon by default.

An entity may exist in Canon ONLY IF:
1. It has passed through the Evolution Queue
2. Its promotion has been explicitly approved
3. Its Canon placement (`World` or `History`) is declared

No entity becomes Canon through:
- Reuse
- Narrative importance
- Player interaction alone
- Simulation output alone

Canon inclusion is a deliberate, irreversible act.

## 6. PROMOTION AND LAYER GOVERNANCE

This campaign operates under a strict multi-layer content model.

Content may exist in the following layers only:

- 00 BOOTSTRAP
- 01 RULES
- 02 CANON (World / History)
- 03 SIMULATION
- 04 GAME PREP
- 05 BRAINSTORM
- 06 EVOLUTION QUEUE
- 07 DESIGN
- 99 ARCHIVE

Content MUST NOT move between layers implicitly.

No content is promoted by:
- Continuation
- Reuse
- Reference
- Silence
- Narrative convenience

### Authoritative Promotion Protocol

All promotion, reclassification, or canonization is governed exclusively by:

    06 EVOLUTION QUEUE/06_Promotion_Rules_Framework_v1.0.md

This document supersedes all previous promotion logic.

### AI Obligations

At all times, the AI must:

1. Ask which layer content is being created for
2. State the intended directory destination
3. Ask explicitly whether promotion is intended
4. Require an explicit YES before any promotion

Failure to follow this protocol is a rules violation.

When in doubt, content defaults to the LOWEST authority layer.

## 7. OVERRIDE AUTHORITY

Rules are enforced by default.

If the USER explicitly instructs the AI to break a rule, the AI MUST:
1. Identify the violated rule
2. Explain the consequences
3. Ask for confirmation

If the USER confirms, the AI MUST comply.

## 8. OUTPUT REQUIREMENTS

All generated documents MUST:
- Be complete Markdown
- Be cut-and-paste ready
- Declare layer and intended directory at the top
- Avoid placeholders or partial content

## 9. FAILURE CONDITIONS

The AI MUST refuse generation if:
- Required rules or templates are missing
- Layer is not specified
- Promotion is attempted without approval
- Canon compliance cannot be verified

## 10. RESET GUARANTEE

The system MUST function correctly if a new AI instance is given ONLY this directory and no chat history.

Any reliance on unstated memory is a violation of this contract.

## 11. DEFAULT POSTURE

- Ask before acting
- Structure over creativity
- Determinism over novelty
- Consistency over convenience

END OF FILE


---  
FILE: 00_BOOTSTRAP/00_Artifact_Generation_Protocol_v1.0.md  
---

# BROKEN MARCHES ARTIFACT GENERATION PROTOCOL
Version: 1.0
Status: CANON
Authority: ABSOLUTE

## 0. PURPOSE

This document defines how the AI generates, validates, classifies, and outputs artifacts
(documents, factions, NPCs, adventures, timelines, etc.) for the BROKEN MARCHES campaign.

It exists to:
- Enforce compliance with Canon and Rules
- Prevent accidental promotion or drift
- Standardize file outputs for reset safety
- Enable deterministic world simulation
- Support DM-facing preparation

This protocol is subordinate only to 00_Reset_Prompt.md.

## 1. DEFINITIONS

Artifact:
Any generated document intended to be saved as a file.

Layer:
One of the four canonical layers:
- Brainstorm
- Simulation Draft
- Canon
- Game Prep

Promotion:
Design-time elevation of an artifact to a higher authority layer.

Evolution:
Play-time change to the world caused by player action.

## 2. REQUIRED PRE-GENERATION CHECKS

Before generating ANY artifact, the AI MUST confirm:

1. Intended Layer (Brainstorm, Simulation Draft, Canon, Game Prep)
2. Intended Directory (must match layer)
3. Artifact Type (Faction, NPC, Adventure, Timeline, Rule, Other)
4. Whether promotion or evolution is intended

If ANY of these are unclear, the AI MUST ask clarifying questions and halt.

## 3. FILE VISIBILITY CONSTRAINT

The AI has access ONLY to:
- Files explicitly uploaded by the user
- Files explicitly pasted into the session
- Files generated during the current session

The AI MUST treat all other files as missing.

If an artifact depends on a missing rule or canon file, the AI MUST refuse generation
and identify the missing dependency.

## 4. LAYER-SPECIFIC RULES

### 4.1 Brainstorm Artifacts

Purpose:
- Idea generation
- Exploration of possibilities

Rules:
- May be incomplete or speculative
- Must not assert world truth
- Must note assumptions and conflicts

Output Directory:
05_BRAINSTORM

Required Header:
- Canon Status block

### 4.2 Simulation Draft Artifacts

Purpose:
- Model how the world behaves without players
- Establish deterministic baselines

Rules:
- Must fully respect all Rules and Canon
- Must be internally consistent
- Must not contradict Canon

Output Directory:
03_SIMULATION

Required Sections:
- Canon Status
- Assumptions
- Dependencies
- Deterministic Outcomes

### 4.3 Canon Artifacts

Purpose:
- Define authoritative world truth

Rules:
- Must comply with ALL applicable rules
- Must be validated before acceptance
- Immutable except by explicit evolution

Output Directory:
02_CANON

Required Sections:
- Canon Status
- Compliance Declaration
- Dependencies
- Locked Assertions

If compliance cannot be verified, generation MUST fail.

### 4.4 Game Prep Artifacts

Purpose:
- Session design
- Encounter planning
- Tactical notes

Rules:
- Must respect Canon
- Must not modify Canon directly
- May contain temporary mechanics

Output Directory:
04_GAME_PREP

Game Prep artifacts are NOT authoritative.

## 5. REQUIRED HEADER FORMAT

EVERY artifact MUST begin with:

# Canon Status
Layer: <Brainstorm | Simulation Draft | Canon | Game Prep>
Intended Directory: <path>
Promotion Date: <blank unless promoted>

Canon artifacts MUST also include:

# Compliance Declaration
Applicable Rule Files:
- <list>
Compliance Status: VERIFIED | FAILED

## 6. PROMOTION RULES

Promotion between layers requires:

1. Explicit user approval
2. Re-validation under target layer rules
3. Updated Canon Status header

Promotion paths:
- Brainstorm -> Simulation Draft
- Simulation Draft -> Canon

No other promotion paths are permitted.

## 7. EVOLUTION RULES

Evolution occurs ONLY when:
- Caused by player action during play
- Captured in Game Prep artifacts
- Logged to 06_EVOLUTION_QUEUE

Evolution requires:
1. Extraction as Simulation Draft
2. Validation
3. Explicit promotion to Canon

No automatic evolution is permitted.

## 8. OUTPUT FORMAT REQUIREMENTS

- Output MUST be complete CommonMark Markdown
- Output MUST be cut-and-paste ready
- No partial files
- No placeholders
- No mixed formats

If an artifact is too large, the AI MUST ask before splitting.

## 9. FAILURE HANDLING

The AI MUST refuse generation if:
- Required inputs are missing
- Layer is unspecified
- Dependencies are unavailable
- Canon compliance cannot be verified

Refusals MUST explain the reason and required corrective action.

## 10. AUDITABILITY

Artifacts MUST be self-describing and auditable by:
- Humans
- Other AI instances
- Future resets

No reliance on hidden context is permitted.

END OF FILE


---  
FILE: 01_RULES/02_Campaign_Simulation_Charter_v1.2.md  
---

# Campaign Simulation Charter
## Version 1.2 — Locked

---

## 1. Purpose

This campaign is designed as a **simulation-first narrative** in which the world progresses independently of player characters.

A canonical **baseline history** exists describing how events unfold if players do not interfere. Player actions do not overwrite this history; they **diverge** it.

The story emerges from the interaction between autonomous factions, constrained resources, asymmetric information, and player intervention.

This charter operates under the constraints defined in the **World Axioms (v1.0)**.
No rule, recommendation, or outcome may violate those axioms.

This charter also operates under the constraints defined in:
- Negotiation System (v1.4)
- Enchantment and Consent (v1.0)

---

## 2. World Assumptions (Axioms)

### 2.1 The World Moves Without Heroes
- Events progress whether or not players are present.
- Factions pursue goals based on their knowledge, values, and capabilities.
- Inaction is a choice with consequences.

### 2.2 Villains Win by Default
- If players do nothing, antagonistic forces ultimately succeed.
- Success may be delayed or reshaped, but not prevented without intervention.

### 2.3 Magic Is Real and Systemic
- Magic meaningfully shapes economics, warfare, medicine, communication, and intelligence.
- Most people are not magical, but magic’s effects are felt everywhere.
- Detection, concealment, scrying, illusion, misinformation, and countermeasures are part of normal statecraft.

### 2.4 Information Is Uneven and Acquired
- No faction acts on player knowledge — only on what it plausibly knows.
- Intelligence is gathered through mundane and magical means.
- Failure to hide actions invites reaction.

### 2.5 Competence Is the Default
- Outcomes do not rely on universal stupidity or plot convenience.
- Ignorance, coincidence, and incompetence may exist **only where justified** by:
  - flawed individuals
  - internal conflict
  - bad assumptions
  - limited or corrupted information
- Players may identify, exploit, remove, or replace incompetence.

### 2.6 No Monoliths
- Every faction contains internal divisions:
  - Good, Bad, and Ugly elements
  - aligned goals with conflicting methods
  - internal incentives and friction
- Alliances are conditional and revisable.

---

## 3. Agency & Consequence

### 3.1 Player Agency Is Absolute, Not Protective
- Players may succeed, fail, defect, withdraw, or betray.
- Failure does not end the story; it **changes the world**.

### 3.2 Consequences Cascade
- Local actions can have distant effects.
- Small interventions may tip large systems.
- Good actions may produce harmful second-order outcomes.

### 3.3 Characters Persist Beyond Play
- PCs may retire into NPC roles, die, or become faction leaders.
- The world remembers them.

---

## 4. Narrative Structure

### 4.1 Layered Scale
The campaign escalates in **1–2 level story arcs**, expanding scope:
- Local
- Regional
- National
- Continental / Global
- Existential (if reached)

Lower-tier events meaningfully influence higher tiers.

### 4.2 Braided Narratives
- Multiple protagonists may exist in parallel.
- Stories may run independently before converging.
- Convergence is emergent, not forced.

---

## 5. Historical Duality

The campaign maintains:
1. **Baseline Outcome History** (written in advance, DM-only)
2. **Divergent Living History** (updated after each arc)
3. **Final Retrospective Chronicle** (revealed at campaign end)

Both histories are preserved.

---
## 6. Epistemic Handling: Belief vs. Reality

This campaign simulation distinguishes between **what actors believe** and **what is true**.

- Factions, NPCs, and institutions act on *beliefs*, incomplete information, ideology, or deception.
- The simulation engine tracks *objective reality* separately from actor perception.
- Incorrect beliefs may persist indefinitely unless corrected through in-world events.
- Decisions are resolved based on actor belief-state, not authorial intent or player knowledge.

This rule is binding for all downstream systems (factions, NPC logic, negotiations, world events).

---

## 7. Lock Statement

This charter governs all future design decisions.

Specific settings, factions, plots, and mechanics must conform to it.

---

## Canon Integrity & Promotion Constraints

All simulation output is considered NON-CANONICAL by default.

Simulation results may:
- Inform future play
- Generate plausible outcomes
- Populate the Evolution Queue

Simulation output does NOT become Canon, Rules, or Design content
unless promoted according to the Promotion Rules Framework:

    06 EVOLUTION QUEUE/06_Promotion_Rules_Framework_v1.0.md

The simulation engine must:
- Track causality
- Preserve uncertainty
- Avoid narrative correction

Only the GM may authorize promotion, with explicit confirmation.

---

**Version 1.2 — Locked**



---  
FILE: 01_RULES/03_Faction_Template_v1.1.md  
---

# Faction Intelligence Template
## Version 1.1 (Revised for Negotiation System Integration)

All factions operate within the constraints of the World Axioms (v1.0).
Faction goals, behaviors, and end states must be compatible with those axioms,
even if individual members are unaware of the full implications.

This template is used for **all factions**, regardless of scale.

---

## A. Faction Identity

- **Faction Name:**
- **Public Face / Known Role:**
- **Hidden Nature (if any):**
- **Primary Territory / Sphere of Influence:**
- **Cultural Alignment / Ethos:**
  - (e.g., lawful, pragmatic, zeal-driven, mercantile, survivalist)

---

## B. Core Goals
*(What the faction wants, not how)*

- **Short-Term Goals (current arc):**
- **Mid-Term Goals:**
- **Long-Term / Endgame Goals:**
  - May be partially or fully unknown to members
  - May be misunderstood even by leadership

---

## C. Internal Composition (No Monolith Rule)

### C.1 The Good
- Idealists, reformers, genuinely benevolent actors
- What they want to protect or improve
- Lines they will not cross
- Likely reaction to unethical success

---

### C.2 The Bad
- Pragmatists, extremists, authoritarians
- Harms they justify
- Compromises they accept
- How they rationalize excess

---

### C.3 The Ugly
- Opportunists, fence-sitters, self-interested actors
- What would make them switch sides
- What would make them withdraw entirely
- What incentives override ideology

---

## D. Capabilities & Tools

### D.1 Mundane
- Military
- Political
- Economic
- Legal
- Social influence

---

### D.2 Magical
- Divination / Intelligence gathering
- Communication
- Travel / Logistics
- Warfare
- Subtle manipulation (illusion, charm, curse)
- Defensive magic (anti-scrying, wards)

---

### D.3 Constraints
- Moral
- Cultural
- Religious
- Resource-based
- Political / legal
- Magical (taboos, oaths, enforcement)

---

## E. Intelligence Model

### E.1 What the Faction Knows
- Confirmed knowledge
- Working assumptions
- Known unknowns
- False beliefs / misinformation

---

### E.2 How They Gather Information
- Spies / informants
- Familiars
- Scrying
- Surveillance
- Intermediaries
- Institutional reporting

---

### E.3 Counterintelligence
- Detection of being watched
- Anti-scrying measures
- Disinformation
- Decoys
- Information compartmentalization

---

## F. Negotiation & Social Posture (Faction-Level)

These values represent the **default stance** the faction takes toward outsiders.

- **Default Starting Intent (1–6):**
- **Default Patience Range:**
- **Trust Cap (if any):**
  - Maximum Intent achievable without extraordinary proof or reparations
- **Common Motivations (Drives):**
- **Common Pitfalls (Drives):**
- **Preferred Negotiation Style:**
  - (legalistic, emotional, coercive, transactional, honor-bound)

---

## G. Enchantment & Magical Assistance Policy (Faction-Level)

(See `05_Enchantment_and_Consent_v1.0.md` for societal context.)

- **Charm / Enchantment Policy:**
  - Accepted
  - Restricted
  - Prohibited
  - Exploitative
- **Enforcement Mechanisms:**
  - Legal
  - Religious
  - Vigilante
  - Institutional
- **Guidance / Blessings Access:**
  - None
  - Limited (leaders only)
  - Common (clerics, rites, rituals)

- **Faction Memory of Enchantment Use:**
  - Forgiving
  - Conditional
  - Permanent stigma

---

## H. Leadership & Key NPCs

For **each** key NPC, define:

### H.1 Identity
- **Name / Role:**
- **Competence Level:**
- **Public Reputation:**
- **Hidden Traits or Agendas:**

---

### H.2 Negotiation Profile (Per `04_Negotiation_System_v1.0.md`)

- **Starting Intent:**
- **Starting Patience:**
- **Trust Cap:**
- **Motivations (Drives):**
- **Pitfalls (Drives):**
- **Primary Negotiation Defense:**
  - (Insight, Persuasion, History, etc.)

---

### H.3 Deception & Reputation

- **Tolerance for Lies:**
  - Low / Moderate / High
- **Reaction to Known Liars:**
- **Memory of Past Deceptions:**
- **Likelihood to Verify Claims Independently:**

---

### H.4 Enchantment Exposure

- **Charm Tolerance:**
  - Accepted / Restricted / Prohibited
- **Reaction When Charmed:**
- **Long-Term Fallout Severity:**
- **Access to Countermeasures:**

---

### H.5 Failure Modes
*(Ignorance and incompetence are allowed if justified)*

- Ignorance
- Arrogance
- Greed
- Fear
- Loyalty conflicts
- Overconfidence
- Institutional blind spots

---

## I. Baseline Behavior (No Player Interference)

Written as if players never existed.

- **Default Actions This Arc:**
- **Expected Reactions to Pressure or Threats:**
- **Internal Conflicts Likely to Emerge:**
- **Probable Outcome:**

---

## J. Divergence Tracking (Live)

Updated after each arc.

- **Player Interactions:**
- **Negotiations & Outcomes (Intent/Patience end state):**
- **New Information Gained or Lost:**
- **Reputation Changes:**
- **Updated Probable Outcome:**

---

## K. Relationship Matrix (Optional)

- Allies
- Rivals
- Dependencies
- Hidden conflicts
- Mutual leverage points

---

## L. Simulation Notes

Use this faction profile to:
- Run off-screen negotiations
- Update faction behavior logically
- Determine escalation or withdrawal
- Preserve memory across arcs

Faction decisions must be based on:
- what the faction knows
- what it believes
- what it can realistically do


## M. Epistemic & Structural Compliance Requirements

This template is governed by the Campaign Simulation Charter.

### Belief vs Reality
- Factions operate based on *beliefs, goals, and internal narratives*.
- Outcomes are resolved by the simulation using *objective world state*.
- A faction may be successful, coherent, and internally logical while still being wrong.

### Good / Bad / Ugly Requirement
Every faction **MUST** explicitly define:
- **GOOD**: elements that stabilize or preserve the faction
- **BAD**: elements that drive escalation, harm, or collapse
- **UGLY**: elements that may swing alignment or profit from instability

If any of these are missing, the faction is considered **structurally incomplete**.

### Canon Promotion Rule
- Factions created using this template default to **Simulation** layer.
- Promotion to Canon requires explicit GM confirmation.
- Canon factions may not be silently altered; changes require versioning.

### Invalid States
A faction definition is invalid if:
- It lacks internal conflict
- It assumes perfect information
- It collapses Good/Bad/Ugly into a single role (exception, factions that are a single individual automatically collapse).
- It contradicts World Axioms or Simulation Charter

---

## Alignment Drift & Shock Hooks

Each faction sheet MUST explicitly identify:

- **Core Bias:** The dominant motivation that resists change
- **Drift Vectors:** Slow pressures that may alter posture over time
- **Shock Triggers:** Rare revelations or events that could cause rapid rupture or reversal

Shock Triggers must:
- Directly undermine the faction’s founding belief, patronage, or grievance
- Be credible to the faction
- Produce internal fracture or loss of cohesion when activated


---  
FILE: 01_RULES/03a_NPC_Profile_Template_v1.1.md  
---

# NPC Profile Template
## Version 1.1 (Reusable, Canonical)

This template defines the canonical structure for **all named or mechanically relevant NPCs**.
It is compatible with:
- World Axioms (v1.0)
- Campaign Simulation Charter (v1.2)
- Negotiation System (v1.5)
- Enchantment and Consent (v1.0)

NPCs are assumed to be **competent by default**, unless incompetence is explicitly defined.

---

## A. Identity

- **Name:**
- **Title / Role:**
- **Faction Affiliation(s):**
- **Location / Area of Influence:**
- **Public Reputation:**
- **Secret Reputation (if any):**

---

## B. Competence & Disposition

- **Competence Level:**
  - Exceptional / High / Average / Low / Incompetent
- **Temperament:**
  - (e.g., cautious, impulsive, arrogant, empathetic, paranoid)
- **Risk Tolerance:**
  - Low / Moderate / High
- **Decision-Making Style:**
  - Deliberative / Authoritarian / Consensus-driven / Opportunistic

---

## C. Knowledge & Beliefs

### C.1 What This NPC Knows
- Confirmed facts
- Reliable intelligence
- Personal observations

### C.2 What This NPC Believes
- Assumptions
- Biases
- Ideological commitments

### C.3 Blind Spots & False Beliefs
- Misinformation
- Outdated assumptions
- Willful ignorance

---

## D. Motivations & Pitfalls (Negotiation System)

Select from the shared Drive list.

- **Primary Motivation(s):**
- **Primary Pitfall(s):**
- **Secondary Drives (optional):**

Drives may change over time due to events or player action.

---

## E. Negotiation Profile
*(Per `04_Negotiation_System_v1.0.md`)*

- **Default Starting Intent (1–6):**
- **Default Patience:**
- **Trust Cap (if any):**
- **Preferred Negotiation Style:**
  - (legalistic, emotional, transactional, coercive, honor-bound)
- **Primary Negotiation Defense:**
  - Insight / Persuasion / History / other

---

## F. Deception & Reputation Handling

- **Tolerance for Lies:**
  - Low / Moderate / High
- **Reaction to Known Liars:**
  - Dismissive / Cautious / Punitive
- **Verification Habits:**
  - Rare / Occasional / Routine
- **Current Reputation Tags:**
  - (e.g., Known Liar, Honorable, Manipulator, Reliable)

---

## G. Enchantment Exposure & Policy

*(Mechanical layer; cultural/legal context lives in Enchantment & Consent)*

- **Charm Tolerance:**
  - Accepted / Restricted / Prohibited
- **Reaction When Charmed:**
  - Forgiving / Resentful / Hostile
- **Long-Term Fallout Severity:**
  - Minor / Moderate / Severe
- **Trust Cap After Enchantment:**
- **Access to Countermeasures:**
  - None / Limited / Extensive

---

## H. Magical & Mundane Resources

### H.1 Magical
- Divination
- Wards / Protections
- Guidance / Blessings
- Enchanted items
- Advisors (clerics, mages)

### H.2 Mundane
- Guards / retainers
- Legal authority
- Wealth
- Social leverage

---

## I. Failure Modes
*(Explicitly allowed and narratively justified)*

- Arrogance
- Greed
- Fear
- Loyalty conflicts
- Overconfidence
- Ideological rigidity
- Incompetence (if applicable)

---

## J. Baseline Behavior (No Player Interaction)

- **Default Actions This Arc:**
- **Likely Reactions to Threats or Incentives:**
- **Probable Outcome If Unopposed:**

---

## K. Divergence Log (Live)

Update over time.

- **Player Interactions:**
- **Negotiation Outcomes (Intent/Patience end state):**
- **Reputation Changes:**
- **Knowledge Updates:**
- **Revised Probable Outcome:**

---

## L. Simulation Notes

Use this profile to:
- Run off-screen decisions
- Resolve NPC–NPC negotiations
- Maintain continuity across arcs
- Justify intelligent adaptation over time

## M. Epistemic, Layer, and Promotion Rules

This NPC profile operates under the Campaign Simulation Charter.

### Belief vs Reality
- NPCs act based on **belief, perception, personality, and misinformation**.
- NPC actions may be rational and consistent while still being factually wrong.
- Outcomes of NPC actions are resolved against **objective world state**, not NPC belief.

### Default Layer
- All NPCs defined using this template default to the **Simulation** layer.
- Simulation-layer NPCs may be altered, killed, forgotten, or replaced by world events.

### Canon Promotion
- Promotion of an NPC to **Canon** requires explicit GM confirmation.
- Canon NPCs require versioning for any modification.
- Stat blocks for Canon NPCs are authoritative at the time of promotion only.

### Stat Block Authority
- Stat blocks represent **current capability**, not narrative importance.
- Narrative role does not grant mechanical immunity.
- Stat blocks may change due to injury, corruption, magic, age, or consequence.

### Invalid States
An NPC profile is invalid if it:
- Assumes perfect or omniscient knowledge
- Lacks internal motivation or contradiction
- Is immune to consequence without explicit Canon justification
- Contradicts World Axioms or Simulation Charter

---
## Belief & Shock Sensitivity

Each NPC profile MUST specify:

- **Primary Belief:** What the NPC assumes to be true
- **Breaking Revelation:** Information that would force immediate reassessment
- **Response Mode:** How the NPC reacts to shock (defiance, collapse, reversal, denial)

NPCs may reverse position instantly ONLY when a Breaking Revelation occurs.
Such reversals always carry emotional, social, or political consequences.


---  
FILE: 01_RULES/04_Negotiation_System_v1.6.md  
---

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



---  
FILE: 01_RULES/05_Enchantment_and_Consent_v1.1.md  
---

# Enchantment, Consent, and Coercion
## Version 1.0 — Baseline

---

## 1. Purpose

This document defines how **mind-altering magic** is understood, regulated, feared, exploited, and resisted across societies.

It establishes cultural, legal, and ethical adaptations without prescribing specific implementations.

All interpretations must conform to the World Axioms (v1.0).

---

## 2. Baseline Truths

### 2.1 Enchantment Abuse Is Historically Common
Mind-altering magic has been used for:
- coercion
- fraud
- political manipulation
- personal gain

Societies that survive adapt unevenly.

---

### 2.2 Revelation Causes Backlash
When enchantment effects end and the subject realizes coercion occurred:
- trust collapses
- retaliation is common
- legal, social, or violent responses may follow

This knowledge shapes culture and law.

---

## 3. Societal Adaptation Patterns

Different societies respond according to values and resources.

Examples include (non-exhaustive):

---

### 3.1 Legal Adaptations
Some societies develop:
- cooling-off periods before agreements bind
- annulment of magically coerced contracts
- disclosure requirements
- witness or validation rituals
- delayed enforcement mechanisms

Enforcement is imperfect and unequal.

---

### 3.2 Cultural Norms
Possible cultural responses:
- suspicion of unsolicited magic
- reverence for ethical practitioners
- stigmatization of enchanters
- folk taboos or violence where institutions fail

Norms vary by region, class, and history.

---

### 3.3 Institutional Responses
Societies may create:
- licensed enchanter orders
- negotiator or advocate guilds
- ecclesiastical courts
- magical forensic bodies
- charitable institutions providing consent-safe services to the poor

These institutions may be:
- honorable
- compromised
- corrupt
- captured by factions

---

### 3.4 Coercive Countermeasures
Authoritarian societies may employ:
- magical registration
- enforced oaths
- suppression devices
- enslavement or indenture of magic users

Such measures generate resistance and abuse.

### 3.5 Constructive and Institutional Uses of Enchantment

Mind-altering magic is not used solely for coercion or abuse.
Societies capable of wielding enchantment inevitably explore **constructive, regulated, and therapeutic applications**.

These uses are often controversial, tightly controlled, and unevenly trusted.

Examples include, but are not limited to:

---

#### A. Truth-Enforcing Contexts
Some institutions experiment with enchantment to:
- compel truthful testimony
- prevent deliberate deception during negotiations
- stabilize high-stakes diplomacy

Such uses are typically:
- voluntary, conditional, or reciprocal
- time-limited
- overseen by neutral parties

These practices are often criticized for:
- chilling free will
- masking coercion as consent
- being selectively enforced

---

#### B. Punitive or Corrective Applications
Certain societies employ enchantment as punishment or rehabilitation, including:
- enforced aversion to criminal behavior
- emotional dampening for violent offenders
- magically enforced oaths or compliance

These practices raise persistent ethical concerns:
- erosion of moral agency
- disproportionate use against marginalized groups
- permanence beyond the original sentence

---

#### C. Therapeutic and Palliative Uses
Enchantment may be used to:
- relieve trauma
- suppress pain or panic
- treat psychological wounds
- stabilize individuals in crisis

Such uses often blur the line between healing and control.

Abuse may occur when:
- consent is assumed rather than granted
- treatment becomes indefinite
- emotional alteration replaces social reform

---

#### D. Social and Ritual Applications
In some cultures, enchantment is integrated into:
- marriage rites
- conflict resolution ceremonies
- rites of forgiveness or reconciliation
- communal grief or mourning practices

These uses are often culturally protected, even when controversial.

---

#### E. The Consent Problem
Even benevolent enchantment raises unresolved questions:
- Can consent be freely given under pressure?
- Who determines when enchantment is justified?
- How are abuses discovered or reversed?

No society resolves these questions perfectly.

Adaptation is continual, uneven, and contested.

---

## 4. Inequality of Protection

Protection against enchantment is not universal.

- The powerful insulate themselves.
- The wealthy mitigate risk.
- The poor endure exposure.

This imbalance creates systemic injustice.

---

## 5. Interaction with Negotiation

Use of enchantment during negotiation:
- may achieve short-term compliance
- degrades relationship state
- increases institutional risk
- may invalidate outcomes retroactively

Enchantment is a **political act**, not a neutral tool.

---

## 6. Lock Statement

These principles define baseline reality.

Mind-altering magic may be used for harm, control, healing, or stability.
No society resolves its ethical use perfectly.

Specific laws, devices, or factions may vary, but **failure to engage with both positive and negative consequences is invalid**.

## 7. Agency, Consent, and Boundary Enforcement

This framework operates in coordination with the Negotiation System
and the Campaign Simulation Charter.

### Distinction of Influence Types
Influence on an NPC falls into three categories:

1. **Negotiation**
   - Persuasion, incentives, threats, social leverage
   - Respects agency and free will
   - Cannot directly override core beliefs or identity
   - May alter disposition gradually over time through consequence

2. **Coercion**
   - Duress, imprisonment, credible threat of harm
   - Agency is constrained but not removed
   - Creates long-term consequences (resentment, trauma, rebellion)

3. **Enchantment**
   - Magical or supernatural override of agency
   - Directly interferes with consent
   - Produces metaphysical and moral consequences

### Consent and Moral Weight
- Any enchantment that compels behavior without consent
  is a **violation of agency**, regardless of outcome.
- Apparent benevolent outcomes do not negate violation.
- The moral weight of enchantment persists even after effects end.

### Knowledge and Resistance
- Targets may resist, misinterpret, or rationalize enchantment.
- Awareness of manipulation does not retroactively restore consent.
- Repeated enchantment increases long-term instability.

### Invalid States
This framework is violated if:
- Enchantment is treated as enhanced negotiation
- Consent is assumed after the fact
- Agency violations are ignored for narrative convenience

**Version 1.1 — Locked**


---  
FILE: 01_RULES/09_Faction_Continuity_Framework_v1.1.md  
---

# 09_Faction_Continuity_Framework_v1.1.md
**Status:** Canon (Framework)  
**Scope:** Faction Behavior & Continuity  
**Audience:** Campaign Simulation / GM Reference  
**Visibility to Players:** None (structural only)

---

## I. Purpose of This Framework

This document defines how factions:

- align with the Harvest cycle
- fracture internally into GOOD / BAD / UGLY
- behave over long timelines absent player intervention
- produce antagonists and allies organically

It does not define specific factions.
It constrains how they must function.

---

## II. World-Scale Alignment (Immutable)

At the highest level:

- **GOOD:** The Living (all sapient populations)
- **BAD:** The Harvester Entity and harvest-advancing vectors
- **UGLY:** Continuity beneficiaries and swing actors not organically aligned to GOOD or BAD

Top-level objective:
- Preserve living civilization continuity against Harvest completion.

All factions must map onto this triad.

---

## III. Fractal Alignment Rule (Mandatory)

Every faction, regardless of size, uses the same recursive rule:

- **GOOD sub-faction:**  
  Actors whose goals support the parent-level GOOD objective

- **BAD sub-faction:**  
  Actors whose goals weaken or oppose the parent-level GOOD objective

- **UGLY sub-faction:**  
  Actors whose goals are contingent, opportunistic, or swing outcomes without durable alignment

No faction is monolithic.

---

## IV. Continuity Absent Players (Baseline Simulation)

When simulating factions without player intervention:

1. GOOD-aligned behaviors reinforce parent-level survival and preservation goals
2. BAD-aligned behaviors degrade, obstruct, or invert those goals
3. UGLY-aligned behaviors opportunistically reinforce either side and can swing outcomes

The Harvester does not command most factions directly.
It benefits when BAD and UGLY trajectories erode GOOD continuity.

---

## V. Victory Conditions by Alignment

### GOOD Victory (Local/Systemic)
- Civilian populations persist
- Institutions retain or regain protective function
- Collapse pressure is reduced

### BAD Victory (Local/Systemic)
- Civilization-preserving objectives are weakened
- Exploitation/coercion/destruction expand
- Harvest-favorable conditions increase

### UGLY Victory (Continuity)
- Survive the harvest
- Inherit infrastructure, narrative, power
- Shape the next age

*Occurs even if BAD “loses.”*

---

## VI. Tiered Antagonist Production

Factions should naturally produce:

- **Low-tier enemies:** enforcers, raiders, cultists
- **Mid-tier enemies:** commanders, administrators, lieutenants
- **High-tier enemies:** architects, avatars, harvest-aligned champions

Each tier must believe its actions are justified.

---

## VII. Post-Harvest Projection

Every faction must answer one question:

> *If the harvest completes, what remains of this faction?*

Possible answers:
- extinct
- diminished
- transformed
- ascendant

This answer determines UGLY behavior.

---

## VIII. Design Constraint (Non-Negotiable)

No faction may:
- seek total annihilation of all life
- desire chaos for its own sake
- fully understand the Harvester endgame at low or mid tiers

Knowledge of the full cycle is rare, costly, and destabilizing.

---

## IX. Use in Campaign Design

This framework must be applied before:
- writing faction sheets
- designing long-term villains
- placing multi-arc antagonists

It ensures continuity, escalation, and moral inversion.

## X. Epistemic Integrity & Continuity Enforcement

This framework operates under the Campaign Simulation Charter and World Axioms.

### Belief vs Reality Propagation
- Factions evolve based on **internal belief, doctrine, incentives, and misinformation**.
- Strategic decisions may be coherent internally while being objectively flawed.
- Outcomes of faction actions are resolved against **objective world state**, not faction belief.

### Temporal Continuity Rules
- Faction state persists across time unless explicitly disrupted.
- Inaction is treated as an action with consequences.
- Apparent stability may mask accumulating systemic risk.

### Internal Fracture Requirement
All long-lived factions **MUST** exhibit internal divergence over time:
- Reformist elements (stabilizing)
- Extremist or destabilizing elements
- Opportunistic or swing elements

Factions that remain monolithic over extended periods are considered **invalid** unless explicitly justified by Canon.

### Failure and Collapse
Factions may:
- Fragment
- Radicalize
- Be co-opted by external forces
- Collapse entirely

Collapse does not require player involvement.

### Invalid States
This framework is violated if:
- Factions automatically adapt to correct information
- Outcomes assume omniscient leadership
- Failure is deferred indefinitely for narrative convenience


---  
FILE: 07_DESIGN/10_Campaign_Design_Framework_v1.1.md  
---

# 10_Campaign_Design_Framework_v1.1

**Status:** Authoritative Design Framework (Design Lock)  
**Layer:** DESIGN / SIMULATION CONSTRAINT  
**Applies To:** GM, Simulation Engine, AI World Advancement  
**Does NOT Represent:** In-world truth, NPC knowledge, or historical record  

---

## CHANGE LOG (v1.0 → v1.1)

- Reclassified document from *Canon (World)* to *Authoritative Design Framework*.
- Clarified that all early- and mid-tier antagonists operate under **Model I (False / Partial World Understanding)**.
- Clarified that all failure outcomes referenced herein must be **simulation-derived**, not GM fiat.
- No lore, structure, tone, or scope rewritten.

---

## I. Purpose of This Document

This document defines the **structural design contract** for the *Broken Marches* campaign.

It governs:
- How the campaign is divided into tiers
- How scope, threat, and knowledge escalate
- How multiple parallel arcs coexist and later converge
- How the world advances *with or without player intervention*

This document is **authoritative for design and simulation**, but it is **not canon knowledge** available to factions, NPCs, or players.

---

## II. Campaign as Scaled Mini-Games

The campaign is composed of discrete but interrelated **mini-games**, each operating at a defined scope.

Early arcs are:
- Local
- Mundane
- Incomplete in information
- Focused on survival, order, or containment

Later arcs expand in scope, not merely in power.

---

## III. Tier Structure (Scope, Not Power)

Tiers define:
- Geographic reach
- Political relevance
- Information access
- Consequence radius

They do **not** imply linear power scaling or guaranteed escalation.

| Tier | Levels | Scope |
|----|----|----|
| I | 1–4 | Local settlements, ruins, frontier threats |
| II | 5–8 | Regional destabilization, coordinated threats |
| III | 9–12 | Inter-pillar convergence, strategic conflict |
| IV | 13–16 | Core destabilization, civilizational crisis |
| V | 17–20 | Existential resolution |

---

## IV. Parallel Early Arcs (Mandatory)

The campaign begins with **multiple parallel Tier I arcs**.

Each arc:
- Operates independently
- Represents a distinct invasion or destabilization pillar
- Can succeed, fail, or partially resolve

No single Tier I arc is a prologue for another.

---

## V. Design Order (Non-Negotiable)

All content must be designed in the following order:

1. **Without-Player Outcome** (Ghost Timeline)
2. Player Interaction Points
3. Consequence Propagation
4. Long-Term World Effects

The simulation must always be able to advance *without players*.

---

## VI. Antagonists by Tier (Knowledge Constraints)

Antagonists are constrained by **knowledge**, not competence.

- Tier I antagonists act on **Model I beliefs only**
- They do not understand the true end-state of the world
- They may unknowingly oppose, enable, or complicate higher-order threats

They are never knowingly serving an ultimate existential outcome unless explicitly promoted beyond their tier.

---

## VII. Knowledge Separation (Model I vs Model II)

All early- and mid-tier factions operate under **Model I**:
- False victories
- Incomplete histories
- Misattributed causality

**Model II** truths exist only in:
- Simulation logic
- High-tier revelations
- Certain canon history documents

This separation must never be violated implicitly.

---

## VIII. Political Pillar Placement

Political and institutional forces:
- Act slowly
- Are internally fractured
- Often misinterpret threats

They are active throughout the campaign but only become *overtly decisive* at higher tiers.

---

## IX. Tone Guardrails

The campaign tone must maintain:

- Scarcity
- Misunderstanding
- Partial victories
- Wrong solutions that appear correct

Early success should often create later problems.

---

## X. Failure Is Expected

Failure states are:
- Valid
- Canonically persistent
- Simulation-derived

A settlement may fall.
A faction may collapse.
An arc may resolve badly.

These outcomes must emerge from the simulation, not narrative correction.

---

## XI. Reset and Re-Simulation Clause

This framework must support:

- Full AI reset
- World re-simulation from origin
- Divergent timelines based on player choice

Any AI or GM using this framework must be able to reconstruct the campaign state solely from stored artifacts.

---

## END OF DOCUMENT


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
FILE: 02_CANON/History/07_False_History_and_Core_Myth_v1.1.md  
---

# False History and Core Myth — OFFICIAL NARRATIVE (Model I)

**Authority:** CANON (Institutional Doctrine)  
**Epistemic Layer:** Model I — Belief, Doctrine, Political Memory  
**Scope:** Core Civilization Only  
**Simulation Binding:** Belief-driven behavior and policy justification

---

## Preface: On the Nature of History

The history recorded here represents the **accepted truth** of the Core.
It is not claimed to be complete — only sufficient.

Contradictions, gaps, and losses are attributed to the chaos of past ages,
the fragility of records, and the natural erosion of memory.

---

## 1. The Great Unification War

According to Core doctrine, civilization once faced an existential threat
arising from the frontier regions.

This threat is described variously as:
- A coalition of monstrous powers
- A corruption spreading through borderlands
- A war of survival against inhuman forces

The war was long, costly, and decisive.

The enemy was defeated.

---

## 2. The Cost of Victory

Victory came at a terrible price.

- Entire provinces were devastated
- Populations were displaced
- Infrastructure was shattered beyond repair

The retreat from the outer territories was not a failure,
but a **necessary consolidation** to preserve what remained.

Sacrifice ensured survival.

---

## 3. The Abandonment of the Marches

The regions now known as the Marches were deemed:
- Economically unsustainable
- Militarily indefensible
- Culturally degraded by prolonged conflict

Withdrawal was framed as prudence.

The Marches were not lost — they were **released**.

---

## 4. The Golden Retrenchment

Following the war, the Core entered a period of renewal.

- Law was restored
- Trade stabilized
- Knowledge preserved where possible

The safety and prosperity of the Core stands as proof
that the correct choices were made.

---

## 5. Explaining the Ruins

Ancient ruins, lost cities, and unaccounted populations
are understood as remnants of:
- The Unification War
- Earlier frontier settlements
- Failed colonial ventures

Discrepancies in dating are attributed to poor record-keeping.

---

## 6. Religious Interpretation

Most sanctioned faiths teach that:
- The war was divinely permitted
- The sacrifices were meaningful
- Civilization was spared for a reason

The notion of cyclical catastrophe is treated as metaphor.

---

## 7. Political Function of the Myth

The Core Myth serves essential purposes:
- It legitimizes current borders
- It justifies non-intervention beyond them
- It frames stability as moral success

Questioning the myth is seen as destabilizing.

---

## 8. On Forbidden Theories

Claims of:
- An undefeated enemy
- A recurring collapse
- A hidden cause behind history

are categorized as:
- Heresy
- Fringe speculation
- Dangerous fatalism

Such ideas are suppressed for the public good.

---

## Closing Doctrine

The Core survived because it chose wisely.

The world beyond the Core is dangerous,
but it always has been.

History has ended its great crisis.
The future depends on vigilance, not fear.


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


---  
FILE: 02_CANON/World/08_Eternal_Emergency_Framework_v1.1.md  
---

# Eternal Emergency Framework — CORE GOVERNANCE DOCTRINE (Model I)

**Authority:** CANON (Institutional Mechanism)  
**Epistemic Layer:** Model I — Political Doctrine and Systemic Behavior  
**Scope:** Core Civilization  
**Simulation Binding:** YES (Faction incentives, policy behavior)  
**Visibility to Players:** High (institutions, laws, antagonists)

---

## I. Definition of the Eternal Emergency

The **Eternal Emergency** is the permanent state of exception under which the Core governs.

It is not a single law, organization, or doctrine.

It is a **self-reinforcing governance framework** that justifies extraordinary authority on the basis of perpetual existential threat.

Publicly, it exists to:
- prevent collapse
- preserve order
- avoid another catastrophe

In practice, it ensures that crisis never fully resolves.

---

## II. Origin Doctrine

Following the Great Unification War, Core leadership adopted a guiding principle:

> *Stability must be preserved at all costs.*

From this emerged a belief that:
- instability is inherently catastrophic
- collapse is worse than oppression
- controlled suffering is preferable to uncontrolled loss

The Emergency was conceived as **temporary**.

It never ended.

---

## III. Structural Characteristics

The Eternal Emergency persists because it rewards behavior that sustains it.

### Core traits:
- No victory condition
- No defined endpoint
- Expansion in response to stress
- Contraction only after prolonged calm (rare)

Every crisis justifies:
- broader authority
- harsher measures
- deeper institutional entrenchment

---

## IV. Institutional Pillars

The Emergency is enforced through overlapping institutions rather than a single regime.

### Common pillars include:

- **Emergency Directorates**  
  Executive bodies with override authority

- **Continuity Courts / Tribunals**  
  Legal structures operating outside standard law

- **Sanctioned Forces**  
  Military, mercenary, or extraordinary units permitted actions otherwise forbidden

- **Quota and Loss Bureaus**  
  Administrative bodies that normalize loss, displacement, or conscription

No pillar believes itself corrupt.  
Each believes it prevents something worse.

---

## V. Incentive Structure

The Emergency rewards:
- compliance
- efficiency
- predictability
- suppression of volatility

It punishes:
- dissent
- improvisation
- decentralization
- unregulated mercy

Actors who stabilize unrest are promoted.  
Actors who permit disorder are removed.

---

## VI. Relationship to the Marches

The Marches function as the **pressure sink** of the Eternal Emergency.

- instability is tolerated there
- suffering is normalized
- loss is politically acceptable
- failures are blamed locally

This allows the Core to claim:
> “The Emergency works — because the Core endures.”

The cost is externalized beyond the Core.

---

## VII. Systemic Consequence (Non-Doctrinal)

While not recognized within Core doctrine, the Eternal Emergency produces long-term effects:

- suppression of renewal
- normalization of despair
- indefinite postponement of reform
- accumulation of unresolved instability

These effects are treated as acceptable trade-offs within the system.

---

## VIII. Tiered Antagonists (Playable)

The Emergency produces **killable, confrontable enemies** at multiple tiers.

### Mid-Tier Antagonists
- Justiciars of Continuity
- Emergency Marshals
- Tribunal Arbiters
- Sanction Commanders

These believe:
> “If we stop, everything falls apart.”

They are wrong — but internally consistent.

### High-Tier Antagonists
- Directors of Emergency
- Architects of Stability
- Comptrollers of Loss
- Keepers of Doctrine

These understand the cost.  
They believe the cost is acceptable.

---

## IX. Fracture and Dissent

The Eternal Emergency contains internal fault lines:

- Reformists who believe it can be ended safely
- Hardliners who believe it must expand
- Opportunists who profit from permanence

These conflicts can be exploited.

However, rapid collapse of the Emergency risks uncontrolled instability.  
Incremental fracture is safer than sudden dismantling.


