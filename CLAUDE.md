# D&D 5e Campaign Manager

## Project Overview
An agent-powered campaign management tool for running D&D 5th Edition games.
Designed to assist the DM with NPC generation, encounter management, session prep,
lore tracking, and eventually player-facing features.

## Commercialization Intent
This project may be commercialized. Design with clean separation of concerns,
documented APIs, and no hardcoded campaign-specific content in core logic.
Keep campaign data separate from engine code.

## Current Tech Stack
(Update this as you decide — examples below)
- Language: Python 3.12+ or TypeScript/Node (decide and update)
- Framework: FastAPI (backend) / React (frontend) — or TBD
- Data: JSON files for now, migrate to SQLite or PostgreSQL later
- AI Integration: Anthropic API for NPC dialogue, encounter narration, etc.

## Project Structure
- `src/engine/` — Core game logic (rules, dice, encounter math)
- `src/data/` — Campaign data: NPCs, locations, factions, lore
- `src/agents/` — AI agent definitions and prompts
- `src/api/` — REST endpoints (if building a backend)
- `docs/` — Design docs, campaign world notes, API documentation
- `tests/` — Unit and integration tests

## D&D 5e Rules Context
- Use SRD 5.1 content only for anything that may be distributed publicly
- Non-SRD content (specific monsters, spells from supplements) is for personal use only
- Ability checks: d20 + ability modifier + proficiency (if applicable) vs. DC
- Combat turn order: Initiative (d20 + DEX mod), highest goes first

## Key Features Being Built
1. NPC generator with personality, voice, and motivation
2. Encounter builder with CR balancing
3. Session notes and recap generator
4. Lore/world-building tracker (locations, factions, relationships)
5. [Future] Player-facing session summaries

## Coding Conventions
- All game data stored as structured JSON or dataclasses — no magic strings
- NPC and location IDs must be unique slugs (e.g., `npc-theron-brightwood`)
- AI prompts live in `src/agents/` as separate .md or .py files — not inline strings
- Write tests for all rules logic (dice, modifiers, CR calculations)

## Do Not
- Do not mix campaign-specific lore into the engine code
- Do not use copywritten stat blocks verbatim from non-SRD sources
- Do not make the AI "play the game" — it assists the DM, the DM decides outcomes