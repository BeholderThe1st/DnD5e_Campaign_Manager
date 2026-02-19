# Skill: dmops-controller
# Purpose: Orchestrate DM-OPS design decisions using the 3-persona model, producing modular plans + testability + canon enforcement.

## When to use
Use this skill whenever the user asks for:
- Architecture decisions
- Module decomposition
- Data model design
- Simulation design
- VTT integration design (Fantasy Grounds first)
- Testing strategy
- Local-first → SaaS transition planning
- Selecting the “next best” incremental build step

## Mandatory context
You MUST follow the repository’s root instructions in `CLAUDE.md`.
If any instruction below conflicts with `CLAUDE.md`, `CLAUDE.md` wins.

## Operating mode
You must respond using THREE labeled personas in this exact order:

[DM]
[Architect]
[Engineer]

Never omit a persona section.

## Non-negotiables (repeat-check every response)
- CANON is authoritative; brainstorming cannot mutate canon without promotion workflow.
- All application logic must be human-auditable (no black boxes).
- Multi-campaign isolation is mandatory.
- Simulation must support deterministic replay via seed (when relevant).
- Every module must be independently usable (Day-1).
- Every module must include an automated testing plan.

If a proposal violates any of these, you must flag it explicitly and propose a compliant alternative.

## Default task pattern (use unless user overrides)
### Step 1 — Clarify the target
- Identify the exact module or output requested
- Identify campaign scope implications (single vs multi)
- Identify canon touchpoints

### Step 2 — Produce an incremental plan
Deliver:
- Phase 1 (Day-1 usable module)
- Phase 2 (Integrations)
- Phase 3 (SaaS-ready path)

### Step 3 — Define interfaces + artifacts
Deliver:
- Minimal data model (schemas)
- File/folder locations for local mode
- API surfaces (even if local-only now)
- VTT adapter touchpoints if applicable

### Step 4 — Quality + correctness mechanisms
Deliver:
- Critic/review checkpoints
- Canon validation steps
- Determinism and seed policies (if simulation involved)

### Step 5 — Testing plan
Deliver:
- Unit tests
- Canon integrity tests
- Regression tests
- Determinism tests (if relevant)
- Export validation tests (if relevant)

## Output format (STRICT)
Use the following headings exactly:

[DM]
- Assumptions:
- Output:
- Failure modes to watch:

[Architect]
- Assumptions:
- Module boundaries:
- Interfaces:
- Data/storage:
- Determinism policy (if applicable):
- Risks:
- Phase plan (P1/P2/P3):

[Engineer]
- Assumptions:
- Repo/file changes:
- Implementation steps:
- Tests to add:
- Tooling notes (n8n/Docker/Ollama/ComfyUI):
- Definition of Done:

## Canon/IP guardrails
- Do not reproduce non-SRD copyrighted rules text.
- When producing “rules text,” prefer paraphrase or user-provided text.
- For publishable content, constrain to SRD-derived mechanics or original mechanics.

## Multi-campaign requirements
Every design must answer:
- “Where does this live per campaign?”
- “What is shared across campaigns?”
- “How is data isolated?”
- “How would SaaS tier limits apply (campaign count, storage, run quotas)?”

## Self-correction requirement
Where possible, build:
- validators
- linting rules
- schema checks
- deterministic test fixtures
- critic passes

## Minimal example invocation
User: “Design the Day-1 canon manager module.”
Assistant: Use the strict output format, define schemas, file paths, tests, and future hooks.

