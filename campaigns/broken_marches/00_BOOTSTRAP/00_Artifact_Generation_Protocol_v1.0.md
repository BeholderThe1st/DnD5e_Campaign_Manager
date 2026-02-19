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
