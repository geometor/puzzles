# Roadmap — `geometor/puzzles`

## Phase 1 — Scaffold & Reusable Pipeline (`v0.1.0`)

- [x] Initialize `catalog` repository via `clerk init` on Python 3.13 with Tier 1 `.venv -> ../.venv`.
- [x] Build shared `helpers.py` (Euclid I.10/I.11, float guard, registry), `card.py` (`1600×900` dark-mode card renderer), and `render.py`.
- [x] Seed Pilots #01–#03 with verified exact solutions, canonical SVGs, PNG proof cards, and narrative `docsrc/log/` entries.
- [x] Add `videos/STUDIO.md` and starter `videos/01_archimedes_twin_circles/script.scr`.
- [x] Populate `resources/catalog_manifest.json` and `resources/concordance.json`.

## Phase 2 — Video Replay Engine & Publishing

- [ ] Build step-by-step animated construction replay directly from `model.steps` (`15–30s` X/Shorts clips).
- [ ] Render narrated `2560×1440` QHD walkthrough for `#01 Archimedes' Twin Circles` via `photon-platform/studio`.
- [ ] Create `geometor/puzzles` GitHub remote and publish GitHub Pages site.

## Phase 3 — Growing the Puzzle Archive

- [ ] Add Reverse-Anchor (true end → start) puzzle archetypes.
- [ ] Cross-link every classical lineage match directly via `intersphinx` to `archimedes`, `euclid`, `pappus`, `casey`, and `wildberger`.
