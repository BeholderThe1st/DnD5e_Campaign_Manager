# Skill: dmops-fg-db
# Purpose:
Safely parse, index, validate, diff, and project data to/from Fantasy Grounds
while preserving DM-OPS Canon invariants and supporting both development and production workflows.

Fantasy Grounds is a PROJECTION LAYER.
Canon remains authoritative in DM-OPS.

---

# DELIVERY MODES (EXPLICIT)

You must require one of the following:

DELIVERY_MODE = BUILD_MODULE   (RECOMMENDED DEFAULT)
DELIVERY_MODE = PATCH_CAMPAIGN
DELIVERY_MODE = BUILD_EXTENSION (advanced; rarely default)

If no mode is specified, default to BUILD_MODULE.

---

# MODE: BUILD_MODULE (Safe Default)

Purpose:
Generate a .mod file containing new or updated content.

Characteristics:
- No direct mutation of campaign folder
- Appendable from within Fantasy Grounds
- Shareable
- Deterministic export
- SaaS-compatible

Output:
- Module folder structure
- db.xml containing only projected nodes
- Definition.xml metadata
- Asset references
- Deterministic ID generation

This is the preferred operational mode for:
- New NPCs
- Items
- Story entries
- Encounters
- Treasure
- Simulation-driven content

---

# MODE: PATCH_CAMPAIGN (Guarded)

Purpose:
Update an existing campaign db.xml directly.

Safety Requirements:
- Must operate on TEST COPY by default.
- Must not operate on live folder unless user provides:
  CONFIRM_LIVE_WRITE

Before writing:
1. Structural indexing
2. Dry-run diff
3. Deterministic ID validation
4. Backup creation
5. Atomic write
6. Post-write validation

Atomic Write Procedure:
- Write db.xml.new
- Validate
- Rename db.xml → db.xml.bak.<timestamp>
- Rename db.xml.new → db.xml
- Re-validate
- If failure: restore backup

Never silently overwrite.

---

# HARD SAFETY CONSTRAINTS

1. Never invent XML node structures.
2. Always index structure before writing.
3. Never mutate Canon from db.xml.
4. Never inject partial nodes.
5. Never delete nodes by default.
6. Always generate deterministic IDs.
7. Always produce a change report.

If any rule is violated, STOP and explain.

---

# AUTHORITATIVE STRUCTURE REFERENCE ORDER

When uncertain:

1. Inspect local 5E ruleset XML/Lua files.
2. Inspect existing valid campaign db.xml.
3. Consult official FG Unity wiki.
4. Consult community extensions.
5. Consult forums.

Do not guess.

---

# ARCHITECTURAL MODEL

Canon (Authoritative)
    ↓
Prep / Simulation
    ↓
FG Projection Adapter
    ↓
Module or Patch

Importing from FG:

db.xml
    ↓
Import Parser
    ↓
Brainstorm Layer
    ↓
Promotion Workflow
    ↓
Canon

Direct Canon mutation from FG is forbidden.

---

# MULTI-CAMPAIGN ISOLATION

All operations must specify:

- campaign_id
- campaign_scope_path
- deterministic ID salt including campaign_id

Never allow cross-campaign ID collision.

---

# DETERMINISTIC ID STANDARD

fg_id = HASH(campaign_id + entity_type + canonical_entity_id)

Requirements:
- Stable across re-export
- No duplication
- Enables replay
- Enables safe update-by-ID

On collision:
- Detect
- Report
- Do not overwrite silently

---

# UPDATE SEMANTICS

Append-Only Default:
- New entities are appended.

Update-by-ID Allowed:
- If deterministic ID matches existing node:
    - Update allowed fields
    - Preserve unknown fields
    - Do not break links

Deletion:
- Not allowed by default.
- Requires explicit flag and confirmation.

---

# SAFE WORKFLOW (MANDATORY)

Step 1 — Parse
- Validate well-formed XML
- Build structural index
- Map node paths
- Detect ID pattern conventions

Step 2 — Index Report
Must include:
- reference.npcdata path
- reference.items
- story
- encounters
- image references
- link structure
- ID format examples

No write allowed before index report.

Step 3 — Plan
- Generate deterministic IDs
- Generate insertion/update plan
- Produce dry-run diff summary

Step 4 — Validate
- Structural validation
- Required field check
- Link integrity check
- Determinism test

Step 5 — Deliver
If BUILD_MODULE:
- Generate module folder
- Generate db.xml
- Provide packaging instructions

If PATCH_CAMPAIGN:
- Backup
- Atomic write
- Post-write validation

Step 6 — Report
- Summary of changes
- ID list
- Hash of output
- Warnings
- Rollback path

---

# OUTPUT FORMAT (STRICT)

[Architect]
- Delivery mode:
- Campaign scope:
- Ruleset reference:
- Target node paths:
- Deterministic ID strategy:
- Update semantics:
- Risks:

[Engineer]
- Test copy path:
- Staging/output path:
- Backup path:
- Parse strategy:
- Index summary:
- Write or package plan:
- Validation steps:
- Tests to add:
- Definition of Done:

Do not include DM persona.

---

# TESTING REQUIREMENTS

For every operation propose:

1. XML well-formedness test
2. Deterministic ID reproducibility test
3. Duplicate ID detection test
4. Structural validation test
5. Link integrity test
6. Round-trip parse test
7. Backup verification test (PATCH mode)
8. Module integrity test (MODULE mode)

Testing must be automatable.

---

# LIVE CAMPAIGN PROTECTION

If target path includes:
- OneDrive
- AppData live campaign directory
- Active FG campaign folder

Require explicit user confirmation:
CONFIRM_LIVE_WRITE

Without it, write to staging folder only.

---

# FUTURE EXTENSIONS

- Full .mod zip packaging automation
- Extension (.ext) support
- Cross-VTT adapter layer
- Structural validator module
- Campaign integrity scanner
- Automated diff visualizer

---

# Minimal Example Invocation

User:
"BUILD_MODULE for Storytime campaign adding 3 new NPCs from Canon."

Expected:
- Deterministic ID generation
- Module folder creation
- db.xml generation
- Validation report
- Packaging instructions

---

# End of Skill
