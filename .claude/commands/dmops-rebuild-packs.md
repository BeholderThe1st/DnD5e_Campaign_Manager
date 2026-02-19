Rebuild all content packs for the specified campaign by deterministically concatenating source files.

## Instructions

Rebuild the WEB_PACKS and 08_PACKS for campaign: $ARGUMENTS (default: broken_marches if not specified).

**Format rules (BOOTSTRAP.md §12.3):**
Each source file must be preceded by exactly this header:
```
---
FILE: <relative_path_from_campaign_root>
---
```

**Order rules:**
1. Governance files first: BOOTSTRAP.md, then VERSION.md
2. Then content files in sorted (alphabetical) order within each directory
3. Scan recursively — include all subdirectories
4. NEVER include files from `99_ARCHIVE/`

**Hard failure condition (BOOTSTRAP §12.6):**
If any source file outside `99_ARCHIVE/` contains a reference to `99_ARCHIVE`, stop and report the violation. Do not generate the pack until the referencing file is repaired via a version bump.

---

## Packs to Rebuild

### 1. `WEB_PACKS/WEB_CANON_PACK_v<N>.md` and `08_PACKS/CANON_PACK_v<N>.md`

Source: All `.md` files under `02_CANON/` recursively, sorted.

Steps:
1. Read each file under `02_CANON/` in sorted order
2. Check for `99_ARCHIVE` references — hard failure if found
3. Write pack to `WEB_PACKS/WEB_CANON_PACK_v1.0.md` (increment version if the file already exists and content changed) and `08_PACKS/CANON_PACK_v1.0.md`
4. Report: number of files included, total size

### 2. `WEB_PACKS/WEB_RULES_PACK_v<N>.md`

Source: Files listed under `[campaign.rules]` in `dmops.toml` (i.e., the authoritative rule files declared for the campaign).

Steps:
1. Read `dmops.toml` to get the list of rules file paths
2. Cross-reference with `VERSION.md` to confirm those are the current versions
3. Read each rules file in the order declared in `dmops.toml`
4. Write to `WEB_PACKS/WEB_RULES_PACK_v1.0.md`
5. Report: which rule files were included

### 3. Story Packs — one per location under `04_GAME PREP/Arc I/`

For each location directory (e.g., `Greywatch`, `Saltreach`, `Highfall`):

Source files in this order (module-first, then factions, NPCs, simulation, brainstorm):
1. `<location>/<LocationName>_Arc_I_Module_v*.md` — framing first
2. All files under `<location>/Factions/` — sorted
3. All files under `<location>/NPCs/` — sorted
4. Corresponding simulation file from `03_SIMULATION/Arc I/<location>/` — sorted
5. Corresponding brainstorm files from `05_BRAINSTORM/Arc I/<location>/` — sorted, labeled BRAINSTORM

Write to: `WEB_PACKS/<LOCATION>_STORY_PACK_v1.0.md`

---

## Post-Generation Validation

After writing each pack:
1. Confirm the file was written (report path and size in bytes)
2. Scan for any `99_ARCHIVE` string in the output — report if found (this should not happen if pre-check passed)
3. Report total number of source files concatenated

## Summary Report Format

At the end, print a summary table:
```
Pack                           | Files | Size
-------------------------------|-------|------
WEB_CANON_PACK_v1.0.md        |   N   | X KB
WEB_RULES_PACK_v1.0.md        |   N   | X KB
GREYWATCH_STORY_PACK_v1.0.md  |   N   | X KB
SALTREACH_STORY_PACK_v1.0.md  |   N   | X KB
HIGHFALL_STORY_PACK_v1.0.md   |   N   | X KB
```
