# GEOMETOR • `puzzles`

Exact symbolic compass-and-straightedge geometry puzzles, zero-trig proofs, `1600×900` dark-mode proof cards, chronological narrative logs (`docsrc/log/`), and dual-mode video studies (`videos/`).

---

## 1. Repository Identity & Archetype

- **Organization**: `geometor` (`GEOMETOR`)
- **Package**: `geometor.puzzles` (`src/geometor/puzzles/`)
- **Archetype**: `catalog` (Tier 1 Shared `uv` Workspace: `.venv -> ../.venv`)
- **Work**: *GEOMETOR Puzzles* — phi ARCHITECT

---

## 2. Architectural & Editorial Mandates

1. **Zero Trig, Zero Floats**:
   - Every construction uses pure compass-and-straightedge steps (`geometor.model`) and Rational Trigonometry (`quadrance`, `spread`, `cross_ratio`). Never inject `float`, `sympy.Float`, or `sin`/`cos`/`tan` into proofs or models.
   - Start from the target (*End → Start Analysis*, radical axes, or symmetry dissections) whenever forward synthesis is obscured.
2. **Reusable Package Layout**:
   - `helpers.py`: `assert_model_exact`, `bisect_segment` (I.10), `erect_perpendicular` (I.11), `right_angle_glyph_svg`, and `@puzzle_solution` registry.
   - `card.py`: shared `1600×900` obsidian proof card wrapper and Studio Chromium rasterizer.
   - `solutions/`: one exact module per puzzle (`p01_...`, `p02_...`, `p03_...`).
   - `render.py`: batch verifier (`verify_all_puzzles`) and SVG/card generator (`build_all_assets`).
3. **Chronological Narrative Logs & Video Packages**:
   - Each solved puzzle gets a `docsrc/log/yy.ddd-nn-slug/index.rst` narrative entry embedding its `1600×900` card PNG (`docsrc/_static/cards/`) and referencing its canonical SVG (`docsrc/_static/figures/`).
   - Video source scripts live under `videos/<nn>_<slug>/script.scr` following `videos/STUDIO.md`. Rendered `.mp4`/`.wav` masters remain strictly git-ignored.

---

## 3. Verification Commands (Offline Sandbox Safe)

```bash
/home/phi/PROJECTS/geometor/.venv/bin/python -m pytest
ruff check src tests
publish build --repo /home/phi/PROJECTS/geometor/puzzles
```
