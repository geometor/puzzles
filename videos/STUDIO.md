# GEOMETOR Puzzles — Video Studio Context (`STUDIO.md`)

Project-specific conventions for producing **dual-mode puzzle videos** in **`geometor/puzzles`** via `photon-platform/studio`.

---

## 1. Directory & Tier Policy

Each puzzle video package lives in `videos/<nn>_<slug>/` (e.g., `videos/01_archimedes_twin_circles/`):

### Tier 1 — Git-Tracked Source & Manifests
- `script.scr` — Single source of truth (`=== analysis ===`, `=== construction ===`, `=== demonstration ===`, `[screen: ...]`, `[bell:...]`, `[sfx:...]`, `say:`).
- `youtube.json` — Broadcast metadata and upload state (`long_id`, `short_id`, `published_at`).
- `<slug>.srt` / `<slug>.vtt` — Closed caption tracks.

### Tier 2 — Local Git-Ignored Binary Masters (`gdrive:PHOTON-MEDIA`)
- `<slug>_clip.mp4` — Short `15–30s` step-by-step construction replay (`16:9` X / `9:16` Shorts) with subtle harmonic bell/SFX cues.
- `<slug>_1440p.mp4` — Narrated `60–90s` widescreen master (`2560x1440` QHD, `30 fps` CFR, triggers YouTube VP9).
- `<slug>_short.mp4` — Vertical `1080x1920` Short master.
- `<slug>.wav` / `<slug>.json` / `.tts_cache/` — Master narration audio and cached stems.
- `<slug>_thumb.png` — Thumbnail derived from `docsrc/_static/cards/<nn>_<slug>.png`.

---

## 2. Three-Act Puzzle Script Structure (`script.scr`)

1. **`=== analysis ===`** — State the puzzle and reveal the **End → Start** geometric key (zero trig, zero decimals).
2. **`=== construction ===`** — Walk step-by-step through the pure compass-and-straightedge synthesis from `geometor.model` (one construction step per `[screen: ...]` block).
3. **`=== demonstration ===`** — Show exact symbolic verification, the proof card reveal, and classical lineage in GEOMETOR Press.

---

## 3. Acoustic Vocabulary (`[sfx:...]`)

| Cue | Geometric Event |
| :--- | :--- |
| `[bell:puzzle]` | Act I (`analysis`) opening chime |
| `[bell:construction]` | Act II (`construction`) entry chime |
| `[bell:insight]` | Act III (`demonstration`) entry chime |
| `[sfx:point]` | Plotting a point |
| `[sfx:segment]` | Drawing a segment or line |
| `[sfx:circle]` | Sweeping a compass arc / circle |
| `[sfx:intersect]` | Snapping an intersection point |
| `[sfx:equal]` | Asserting equality / tangency |
| `[sfx:qed]` | Final proof card reveal chord |

---

## 4. Workflow Commands

```bash
# Verify package integrity
studio verify videos/01_archimedes_twin_circles

# Sync local git-ignored binary masters with Google Drive
studio archive sync videos/ geometor/puzzles/videos --direction push
studio archive sync videos/ geometor/puzzles/videos --direction pull
```
