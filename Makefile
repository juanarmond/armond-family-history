.PHONY: check test validate profiles-audit ancestors-audit drop-pages-audit triage-audit privacy-audit intake updates knowledge-base export export-bundle export-legacy install-hooks upload-viewers

PYTHON ?= python3

check: validate test

# Install the repository-health pre-commit gate (runs `make check` on structural
# commits) alongside the existing Git LFS hooks, without clobbering them.
install-hooks:
	@cp .githooks/pre-commit .git/hooks/pre-commit
	@chmod +x .git/hooks/pre-commit
	@echo "Installed .git/hooks/pre-commit — runs 'make check' when a commit touches"
	@echo "data/, scripts/, schemas/, tests/, the Makefile, the viewer or export/."
	@echo "Git LFS hooks are preserved. Bypass a single commit with: git commit --no-verify"

validate:
	$(PYTHON) scripts/validate_data.py

# Advisory (local-only): flag modelled-person profiles that lag the research
# profiles (findings/profiles/ in the pinned intake snapshot). The drop is
# gitignored, so this is not part of `make check`; run it after `make intake`.
# Exits 0 unless --strict.
profiles-audit:
	$(PYTHON) scripts/profile_sync_audit.py

# Advisory: flag people who are the subject of their own vital record but have no
# parentage family — candidates whose record may name parents/grandparents still to
# be modelled (AGENTS.md, Entity connectivity). Heuristic; exits 0 unless --strict.
ancestors-audit:
	$(PYTHON) scripts/ancestor_gap_audit.py

# Advisory (local-only): by sha256, catch a catalogued source/FAN that is missing pages
# still sitting in the retrieval drop — the "the deed has 3 pages but only 1 shows" gap
# the validator cannot see. Run after every drop. Exits 0 unless --strict.
drop-pages-audit:
	$(PYTHON) scripts/drop_page_audit.py

# Advisory (local-only): flag drop images that are neither catalogued (by sha256) nor given
# a resolved triage-ledger disposition ("completed → <ID>" / "duplicate"). Catches a single
# record image that names a modelled person but was left uncatalogued or soft-skipped as
# "corroborative / lead". Run after every drop. Exits 0 unless --strict.
triage-audit:
	$(PYTHON) scripts/triage_audit.py

# Snapshot, verify and pin the retrieval handoff before reading it (Channel A).
# Read the pinned snapshot it prints, never the live drop. Local only.
intake:
	$(PYTHON) scripts/intake.py --strict

# Private strings (private/redaction-terms.txt) must never reach a tracked file or
# the built site. Local only: CI has no private store.
privacy-audit:
	$(PYTHON) scripts/privacy_audit.py --strict

# Regenerate the viewer's "What's new" feed (family-tree-viewer/updates.json): every public
# document (dated from git) merged with the curated editorial entries in updates.yaml. Run
# after cataloguing new sources; commit the regenerated updates.json like entity-index.json.
updates:
	$(PYTHON) scripts/build_updates.py

# Build the AI-assistant knowledge base (family-tree-viewer/kb/): the always-sent
# Tier A knowledge-base.json + name-index.json, plus per-person and per-source Tier B
# files fetched on demand. Generated from data/ with the same privacy filter as the
# public site (living people and their documents excluded). Gitignored; the Pages
# deploy regenerates it into _site/kb. Run locally to serve the family-assistant Worker.
knowledge-base:
	$(PYTHON) scripts/build_knowledge_base.py

# Upload the living-family viewer registry to the Worker as an encrypted secret.
# Edit _local/viewer_registry.json (gitignored) to add or update entries, then run this.
# Requires wrangler in PATH (nvm use 22 first if needed). The Worker uses the registry only when
# its GEMINI_PAID_TIER variable is true (workers/family-assistant/README.md, "Personalisation").
upload-viewers:
	@test -f _local/viewer_registry.json || (echo "Missing _local/viewer_registry.json" && exit 1)
	$(PYTHON) -c "import json,sys; d={k:v for k,v in json.load(open('_local/viewer_registry.json')).items() if not k.startswith('_')}; print(json.dumps(d,ensure_ascii=False))" \
		| wrangler secret put VIEWER_REGISTRY --name family-assistant

test:
	$(PYTHON) -m unittest discover -s tests -v

# Full-backup GEDCOM 7.0 export (everything, no redaction): a local, private
# backup, never committed (owner decision, 2026-10-11). Where the private store
# is present it includes the privately held records in full.
export:
	$(PYTHON) scripts/export_gedcom.py

# GEDZIP (.gdz): one portable ZIP packaging the GEDCOM plus the actual scan
# files, for an off-repo backup. Not committed (it duplicates evidence/ bytes).
export-bundle:
	$(PYTHON) scripts/export_gedcom.py --bundle \
		--output export/armond-family-history.gdz

# Legacy GEDCOM 5.5.1 export for the widest commercial-site import support.
export-legacy:
	$(PYTHON) scripts/export_gedcom.py --gedcom-version 5.5.1 \
		--output export/armond-family-history-5.5.1.ged
