"""Shared exact compass-and-straightedge helpers and puzzle registry."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import sympy as sp
import sympy.geometry as spg
from geometor.model import Model

__all__ = [
    "CARDS_DIR",
    "FIGURES_DIR",
    "REPO_ROOT",
    "PuzzleSpec",
    "all_puzzles",
    "assert_model_exact",
    "bisect_segment",
    "erect_perpendicular",
    "puzzle_solution",
    "right_angle_glyph_svg",
]

REPO_ROOT = Path(__file__).resolve().parents[3]
FIGURES_DIR = REPO_ROOT / "docsrc" / "_static" / "figures"
CARDS_DIR = REPO_ROOT / "docsrc" / "_static" / "cards"


def _has_float(expr: sp.Basic) -> bool:
    """Return True if a SymPy expression contains any ``Float`` atom."""
    return any(isinstance(atom, sp.Float) for atom in expr.atoms(sp.Float))


def assert_model_exact(model: Model) -> None:
    """Raise ``AssertionError`` if any ``Point`` or ``Circle`` in ``model`` holds a float."""
    for el in model:
        if isinstance(el, spg.Point):
            if _has_float(el.x) or _has_float(el.y):
                msg = f"Float contamination in point {model[el].ID}: ({el.x}, {el.y})"
                raise AssertionError(msg)
        elif isinstance(el, spg.Circle):
            if _has_float(el.center.x) or _has_float(el.center.y) or _has_float(el.radius):
                msg = f"Float contamination in circle {model[el].ID}: r={el.radius}"
                raise AssertionError(msg)


def bisect_segment(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
    base_line: spg.Line,
    mid_id: str,
    *,
    mid_classes: list[str] | None = None,
    mid_guide: bool = False,
) -> tuple[spg.Point, spg.Line]:
    """Euclid I.10: construct exact midpoint and perpendicular bisector of ``AB``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: First segment endpoint.
        pt_b: Second segment endpoint.
        base_line: Line containing ``pt_a`` and ``pt_b``.
        mid_id: Identifier assigned to the constructed midpoint.
        mid_classes: Optional semantic/CSS classes for the midpoint.
        mid_guide: If True, mark the midpoint as a guide point.

    Returns:
        Tuple ``(midpoint, perpendicular_bisector_line)``.
    """
    with model.subconstruction(f"bisect_{mid_id}") as scope:
        c_ab = model.construct_circle(pt_a, pt_b, guide=True, by="Post.3")
        c_ba = model.construct_circle(pt_b, pt_a, guide=True, by="Post.3")
        u = model.intersect(c_ab, c_ba, side_of=(pt_a, pt_b, 1), guide=True, by="I.10")
        v = model.intersect(c_ab, c_ba, side_of=(pt_a, pt_b, -1), guide=True, by="I.10")
        perp = model.construct_line(v, u, guide=True, by="Post.1")
        mid = model.intersect(
            perp,
            base_line,
            ID=mid_id,
            classes=list(mid_classes) if mid_classes else [],
            guide=mid_guide,
            by="I.10",
        )
        scope.keep() if mid_guide else scope.keep(mid)
    return mid, perp


def erect_perpendicular(
    model: Model,
    pt: spg.Point,
    ref_pt: spg.Point,
    base_line: spg.Line,
    name: str,
) -> spg.Line:
    """Euclid I.11: erect exact perpendicular to ``base_line`` at ``pt``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt: Foot point on ``base_line``.
        ref_pt: Distinct reference point on ``base_line`` fixing the compass radius.
        base_line: Line on which the perpendicular is erected.
        name: Label for the scoped subconstruction.

    Returns:
        The constructed guide perpendicular :class:`sympy.geometry.Line`.
    """
    with model.subconstruction(f"perp_{name}") as scope:
        c_ref = model.construct_circle(pt, ref_pt, guide=True, by="Post.3")
        opp = model.intersect(c_ref, base_line, other_than=ref_pt, guide=True, by="I.11")
        c_1 = model.construct_circle(ref_pt, opp, guide=True, by="Post.3")
        c_2 = model.construct_circle(opp, ref_pt, guide=True, by="Post.3")
        u = model.intersect(c_1, c_2, side_of=(ref_pt, opp, 1), guide=True, by="I.11")
        v = model.intersect(c_1, c_2, side_of=(ref_pt, opp, -1), guide=True, by="I.11")
        perp = model.construct_line(v, u, guide=True, by="Post.1")
        scope.keep()
    return perp


def right_angle_glyph_svg(
    vx: float,
    vy: float,
    ux1: float,
    uy1: float,
    ux2: float,
    uy2: float,
    size: float,
) -> str:
    """Emit an SVG right-angle square path in y-down coords from math coordinates.

    Args:
        vx: Vertex x-coordinate in math space.
        vy: Vertex y-coordinate in math space.
        ux1: First unit ray x-component.
        uy1: First unit ray y-component.
        ux2: Second unit ray x-component.
        uy2: Second unit ray y-component.
        size: Side length of the square glyph in math units.

    Returns:
        SVG ``<path>`` markup string.
    """
    p1 = (vx + ux1 * size, -(vy + uy1 * size))
    p2 = (vx + (ux1 + ux2) * size, -(vy + (uy1 + uy2) * size))
    p3 = (vx + ux2 * size, -(vy + uy2 * size))
    return (
        f'    <path class="right-angle-glyph" fill="none" '
        f'd="M {p1[0]:.5f} {p1[1]:.5f} L {p2[0]:.5f} {p2[1]:.5f} L {p3[0]:.5f} {p3[1]:.5f}"/>'
    )


@dataclass(frozen=True, slots=True)
class PuzzleSpec:
    """Metadata and callable hooks for one registered exact geometry puzzle."""

    slug: str
    number: int
    title: str
    subtitle: str
    archetype: str
    field: str
    source: str
    lineage: tuple[str, ...]
    build_model_fn: Callable[[], tuple[Model, dict[str, Any]]]
    verify_fn: Callable[[], dict[str, Any]]
    render_fn: Callable[..., dict[str, Path]]


_REGISTRY: dict[str, PuzzleSpec] = {}


def puzzle_solution(
    slug: str,
    *,
    number: int,
    title: str,
    subtitle: str,
    archetype: str,
    field: str,
    source: str,
    lineage: tuple[str, ...] = (),
    build_model_fn: Callable[[], tuple[Model, dict[str, Any]]],
    render_fn: Callable[..., dict[str, Path]],
) -> Callable[[Callable[[], dict[str, Any]]], Callable[[], dict[str, Any]]]:
    """Register a puzzle verification function and its associated hooks.

    Args:
        slug: Unique canonical slug (e.g. ``"01_archimedes_twin_circles"``).
        number: Sequential puzzle index.
        title: Human-readable puzzle title.
        subtitle: Short subtitle or attribution.
        archetype: Constructive proof archetype classification.
        field: Algebraic coordinate field description.
        source: Origin credit or handle.
        lineage: Tuple of classical corpus references.
        build_model_fn: Callable returning ``(model, refs)``.
        render_fn: Callable rendering canonical SVG and card PNG.

    Returns:
        Decorator returning the wrapped verification function unchanged.
    """

    def _decorator(fn: Callable[[], dict[str, Any]]) -> Callable[[], dict[str, Any]]:
        _REGISTRY[slug] = PuzzleSpec(
            slug=slug,
            number=number,
            title=title,
            subtitle=subtitle,
            archetype=archetype,
            field=field,
            source=source,
            lineage=lineage,
            build_model_fn=build_model_fn,
            verify_fn=fn,
            render_fn=render_fn,
        )
        return fn

    return _decorator


def all_puzzles() -> dict[str, PuzzleSpec]:
    """Return all registered puzzle specs ordered by puzzle number."""
    return dict(sorted(_REGISTRY.items(), key=lambda kv: kv[1].number))
