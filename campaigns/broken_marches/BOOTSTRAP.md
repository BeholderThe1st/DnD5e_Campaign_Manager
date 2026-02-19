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
