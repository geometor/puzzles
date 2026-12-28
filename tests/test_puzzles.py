"""Tests for ``geometor.puzzles`` catalog manifest and exact puzzle solutions."""

from __future__ import annotations

import pytest

from geometor.puzzles import solutions as _solutions  # noqa: F401
from geometor.puzzles.catalog import assert_no_floats, load_catalog_manifest
from geometor.puzzles.helpers import CARDS_DIR, FIGURES_DIR, all_puzzles, assert_model_exact


def test_catalog_manifest_and_float_guard() -> None:
    """Verify catalog manifest loading and floating-point prohibition guard."""
    entries = load_catalog_manifest()
    assert len(entries) == 3
    ids = {entry.id for entry in entries}
    assert ids == {
        "01_archimedes_twin_circles",
        "02_median_foot",
        "03_square_semicircles",
    }
    assert_no_floats(0)
    with pytest.raises(TypeError):
        assert_no_floats(1.5)


def test_all_registered_puzzles_verify_exact() -> None:
    """Verify every registered puzzle builds float-free and passes exact proofs."""
    puzzles = all_puzzles()
    assert len(puzzles) == 3
    for slug, spec in puzzles.items():
        model, _ = spec.build_model_fn()
        assert_model_exact(model)
        result = spec.verify_fn()
        assert isinstance(result, dict) and result, f"{slug} returned empty verification result"


def test_generated_assets_exist() -> None:
    """Verify canonical SVG figures and 1600x900 PNG proof cards exist."""
    for slug in all_puzzles():
        svg_path = FIGURES_DIR / f"{slug}.svg"
        png_path = CARDS_DIR / f"{slug}.png"
        assert svg_path.is_file() and svg_path.stat().st_size > 1000, f"Missing SVG: {svg_path}"
        assert png_path.is_file() and png_path.stat().st_size > 10_000, f"Missing PNG: {png_path}"
