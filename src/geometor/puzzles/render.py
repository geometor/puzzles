"""Batch verification and asset renderer for all registered puzzles."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from geometor.puzzles import solutions as _solutions  # noqa: F401
from geometor.puzzles.helpers import all_puzzles

__all__ = [
    "build_all_assets",
    "verify_all_puzzles",
]


def verify_all_puzzles() -> dict[str, dict[str, Any]]:
    """Run exact verification for every registered puzzle solution."""
    results: dict[str, dict[str, Any]] = {}
    for slug, spec in all_puzzles().items():
        results[slug] = spec.verify_fn()
    return results


def build_all_assets(
    *,
    figures_dir: Path | None = None,
    cards_dir: Path | None = None,
    capture_png: bool = True,
) -> dict[str, dict[str, Path]]:
    """Render canonical SVGs and 1600x900 proof card PNGs for all registered puzzles."""
    outputs: dict[str, dict[str, Path]] = {}
    for slug, spec in all_puzzles().items():
        outputs[slug] = spec.render_fn(
            figures_dir=figures_dir,
            cards_dir=cards_dir,
            capture_png=capture_png,
        )
    return outputs
