Bump a campaign rules document to a new version: archive the old file and update VERSION.md.

## Instructions

Implements BOOTSTRAP.md §6 (versioning and archiving) for campaign: $ARGUMENTS

**If no arguments are provided, ask the user for:**
1. Campaign name (default: broken_marches)
2. Document slot name (as it appears in VERSION.md, e.g. "Negotiation System")
3. New version number (e.g. v1.7)
4. Path to the new file (must already exist in the campaign directory)

---

## Steps

### Step 1 — Read VERSION.md

Read `campaigns/<campaign>/VERSION.md`. Find the line declaring the current path for the specified slot.

Example VERSION.md entry:
```
- Negotiation System: `01_RULES/04_Negotiation_System_v1.6.md`
```

Extract the current file path.

### Step 2 — Safety checks (abort if any fail)

1. **New file exists:** Confirm the new file path resolves to a real file. If not, stop and report.
2. **Not a Canon file:** Confirm the current file is NOT under `02_CANON/`. Canon files are immutable without explicit promotion via `/dmops-promote`. If the file is in `02_CANON/`, stop and report: "Canon files cannot be version-bumped directly. Use /dmops-promote."
3. **Not already archived:** Confirm the current file is NOT already in `99_ARCHIVE/`. If it is, something is wrong — stop and report.
4. **Version is actually new:** Confirm the new file path is different from the current path.

### Step 3 — Show the diff summary and ask for confirmation

Print:
```
Version bump summary:
  Slot:         <slot name>
  Current path: <current file path>
  Archive to:   99_ARCHIVE/<filename>
  New path:     <new file path>
  VERSION.md:   Will be updated to point to new path

Proceed? (yes/no)
```

**Do not proceed without explicit "yes" confirmation.**

### Step 4 — Execute (only after confirmation)

1. Create `campaigns/<campaign>/99_ARCHIVE/` directory if it does not exist
2. Move the old file into `99_ARCHIVE/` — preserve the exact filename (no renaming)
3. Update `VERSION.md`: replace the old path reference with the new path reference
4. Verify the changes:
   - Old file is now at `99_ARCHIVE/<filename>` (read it to confirm)
   - New file is at the declared new path (read first line to confirm)
   - VERSION.md now references the new path (read relevant line to confirm)

### Step 5 — Offer a git commit

Print:
```
Version bump complete. Commit this change? (yes/no)
  Proposed message: "chore: bump <slot> to <new version>"
```

If confirmed, stage only the affected files (old archived file, VERSION.md) and commit. Do NOT use `git add .` — stage specifically:
```
git add campaigns/<campaign>/99_ARCHIVE/<old_filename>
git add campaigns/<campaign>/VERSION.md
```

Then delete the old file from its original location using git mv semantics if it was tracked, or a direct file operation if untracked.

---

## Error Handling

- If VERSION.md is not found: stop and report — do not attempt the bump
- If the slot name is not found in VERSION.md: stop and report all valid slot names
- If 99_ARCHIVE/ reference check fails (BOOTSTRAP §12.6): report the violation but do not block the version bump itself (the bump is the fix)
