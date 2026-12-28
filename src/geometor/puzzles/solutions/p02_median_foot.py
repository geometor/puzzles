"""Puzzle #02: Median Foot & Tangent Circumcircle (Igor Tigerrr #4251)."""

from __future__ import annotations

import math
import tempfile
from pathlib import Path
from typing import Any

import sympy as sp
import sympy.geometry as spg
from geometor.explorer.render import write_model_svg
from geometor.model import Model
from geometor.model.algebra import zero_test
from geometor.model.intersections import intersect_2d
from geometor.model.invariants import (
    line_spread,
    polygon_area2,
    quadrance,
    signed_area2,
    vertex_spread,
)

from geometor.puzzles.card import capture_card_png, render_proof_card_html
from geometor.puzzles.helpers import (
    CARDS_DIR,
    FIGURES_DIR,
    assert_model_exact,
    bisect_segment,
    erect_perpendicular,
    puzzle_solution,
    right_angle_glyph_svg,
)

__all__ = [
    "SLUG",
    "build_model",
    "render",
    "verify",
]

SLUG = "02_median_foot"


def build_model() -> tuple[Model, dict[str, Any]]:
    """Construct the exact median-foot witness (a=2, b=4) over pure Q^2."""
    model = Model(name="median_foot_4251", auto_intersect=False, enable_logging=False)

    pt_o = model.set_point(sp.Integer(0), sp.Integer(0), ID="O", classes=["given"])
    pt_a = model.set_point(sp.Integer(2), sp.Integer(0), ID="A", classes=["given"])
    pt_b = model.set_point(sp.Integer(0), sp.Integer(4), ID="B", classes=["given"])

    line_oa = model.construct_line(pt_o, pt_a, guide=True, by="Post.1")
    line_ob = model.construct_line(pt_o, pt_b, guide=True, by="Post.1")
    line_ab = model.construct_line(pt_a, pt_b, guide=True, by="Post.1")

    model.construct_segment(pt_o, pt_a, classes=["given-tri"])
    model.construct_segment(pt_o, pt_b, classes=["given-tri"])
    model.construct_segment(pt_a, pt_b, classes=["given-tri"])

    pt_n, _ = bisect_segment(model, pt_o, pt_a, line_oa, "N", mid_classes=["key-pt"])
    line_bn = model.construct_line(pt_b, pt_n, guide=True, by="Post.1")
    model.construct_segment(pt_b, pt_n, classes=["median"])

    pt_m, _ = bisect_segment(model, pt_o, pt_b, line_ob, "M", mid_classes=["thales-pt"])
    thales = model.construct_circle(pt_m, pt_o, ID="omega_OB", classes=["thales-circle"], by="Post.3")

    pt_p = model.intersect(line_bn, thales, other_than=pt_b, ID="P", classes=["result-pt"])
    model.construct_segment(pt_o, pt_p, classes=["perp-seg"])
    tri_pab = model.construct_polygon([pt_p, pt_a, pt_b], classes=["target-tri"])

    perp_a = erect_perpendicular(model, pt_a, pt_n, line_oa, "at_A")
    _, perp_ab = bisect_segment(model, pt_a, pt_b, line_ab, "M_AB", mid_guide=True)
    pt_c_pab = model.intersect(perp_a, perp_ab, ID="C_PAB", guide=True)
    circum_pab = model.construct_circle(
        pt_c_pab, pt_a, ID="circum_PAB", classes=["circum-pab"], by="Post.3"
    )

    model.assert_perpendicular((pt_o, pt_p), (pt_p, pt_b), by="III.31", label="angle_OPB_right")
    model.assert_spread_equal(
        (pt_o, pt_a, pt_p), (pt_p, pt_b, pt_a), signed=True, by="III.32", label="angle_OAP_equals_PBA"
    )
    model.assert_equal((pt_o, pt_n), (pt_n, pt_a), by="I.10", label="N_is_midpoint_of_OA")
    model.conclude(tri_pab, label="Area(PAB) = a*b^3 / (a^2 + 4b^2) = 32/17 over pure Q.")

    refs: dict[str, Any] = {
        "O": pt_o,
        "A": pt_a,
        "B": pt_b,
        "N": pt_n,
        "M": pt_m,
        "P": pt_p,
        "C_PAB": pt_c_pab,
        "line_oa": line_oa,
        "thales": thales,
        "circum_pab": circum_pab,
        "tri_pab": tri_pab,
    }
    return model, refs


def render(
    *,
    figures_dir: Path | None = None,
    cards_dir: Path | None = None,
    capture_png: bool = True,
) -> dict[str, Path]:
    """Export canonical Explorer SVG and 1600x900 dark-mode proof card PNG."""
    model, refs = build_model()
    assert_model_exact(model)

    pt_p: spg.Point = refs["P"]
    px, py = float(pt_p.x.evalf()), float(pt_p.y.evalf())

    inv17 = 1.0 / math.sqrt(17.0)
    ra_o = right_angle_glyph_svg(0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.22)
    ra_p = right_angle_glyph_svg(px, py, -4.0 * inv17, -1.0 * inv17, -1.0 * inv17, 4.0 * inv17, 0.20)

    ang_ap = math.atan2(py, px - 2.0)
    theta = math.pi - ang_ap
    r_arc = 0.56
    ax1, ay1 = 2.0 - r_arc, 0.0
    ax2, ay2 = 2.0 + r_arc * math.cos(ang_ap), r_arc * math.sin(ang_ap)
    adx = 2.0 + (r_arc * 0.62) * math.cos(math.pi - theta / 2.0)
    ady = (r_arc * 0.62) * math.sin(math.pi - theta / 2.0)
    arc_a = (
        f'    <path class="angle-arc" fill="none" '
        f'd="M {ax1:.5f} {-ay1:.5f} A {r_arc:.4f} {r_arc:.4f} 0 0 1 {ax2:.5f} {-ay2:.5f}"/>'
        f'\n    <circle class="angle-dot" cx="{adx:.5f}" cy="{-ady:.5f}" r="0.036"/>'
    )

    ang_ba = math.atan2(-4.0, 2.0)
    ang_bp = math.atan2(py - 4.0, px)
    bx1, by1 = r_arc * math.cos(ang_ba), 4.0 + r_arc * math.sin(ang_ba)
    bx2, by2 = r_arc * math.cos(ang_bp), 4.0 + r_arc * math.sin(ang_bp)
    mid_b = 0.5 * (ang_ba + ang_bp)
    bdx, bdy = (r_arc * 0.62) * math.cos(mid_b), 4.0 + (r_arc * 0.62) * math.sin(mid_b)
    arc_b = (
        f'    <path class="angle-arc" fill="none" '
        f'd="M {bx2:.5f} {-by2:.5f} A {r_arc:.4f} {r_arc:.4f} 0 0 0 {bx1:.5f} {-by1:.5f}"/>'
        f'\n    <circle class="angle-dot" cx="{bdx:.5f}" cy="{-bdy:.5f}" r="0.036"/>'
    )

    label_overrides: dict[str, dict[str, Any]] = {
        "O": {"x": -0.22, "y": -0.22, "anchor": "end", "font_size_scale": 0.96},
        "N": {"x": 1.0, "y": -0.24, "anchor": "middle", "font_size_scale": 0.96},
        "A": {"x": 2.16, "y": -0.22, "anchor": "start", "font_size_scale": 0.96},
        "M": {"x": -0.22, "y": 2.0, "anchor": "end", "font_size_scale": 0.92},
        "B": {"x": -0.18, "y": 4.18, "anchor": "end", "font_size_scale": 0.96},
        "P": {"x": px + 0.14, "y": py + 0.24, "anchor": "start", "font_size_scale": 0.98},
    }
    for el in model:
        if isinstance(el, spg.Point) and model[el].guide:
            pid = model[el].ID
            if pid and pid not in label_overrides:
                label_overrides[pid] = {"hidden": True}

    extra_labels = [
        {"x": -0.26, "y": 3.05, "text": "b", "anchor": "end", "font_size_scale": 1.15, "ref": "side-b"},
        {"x": 0.50, "y": -0.26, "text": "a/2", "anchor": "middle", "font_size_scale": 0.80, "ref": "side-a2"},
        {"x": 1.50, "y": -0.26, "text": "a/2", "anchor": "middle", "font_size_scale": 0.80, "ref": "side-a2"},
        {"x": 1.06, "y": 1.48, "text": "Δ", "anchor": "middle", "font_size_scale": 1.55, "ref": "delta"},
    ]

    svg_path = (figures_dir or FIGURES_DIR) / f"{SLUG}.svg"
    write_model_svg(
        model,
        svg_path,
        view_box=(-2.35, -4.45, 6.20, 5.15),
        theme="dark",
        graphic_id=SLUG,
        classes=["median-foot-card"],
        include_style=True,
        embed_model_json=False,
        clip_lines=True,
        three_vertex_segments=True,
        smart_labels=True,
        segment_markers=False,
        ref_width_px=720.0,
        label_overrides=label_overrides,
        extra_labels=extra_labels,
        extra_elements=[ra_o, ra_p, arc_a, arc_b],
        aria_label="Median Foot & Tangent Circumcircle — pure compass and straightedge construction",
    )

    svg_text = svg_path.read_text(encoding="utf-8")
    svg_css = """
  svg.geometor-svg.median-foot-card {
    --geom-canvas-bg: #1a1a1e;
    --geom-label-halo: #1a1a1e;
  }
  svg.geometor-svg.median-foot-card .guide,
  svg.geometor-svg.median-foot-card #points circle.guide { display: none !important; }
  svg.geometor-svg.median-foot-card path.given-tri,
  svg.geometor-svg.median-foot-card line.given-tri {
    stroke: #e4e4e7 !important; stroke-width: 2.6px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card polygon.target-tri,
  svg.geometor-svg.median-foot-card path.target-tri {
    fill: rgba(94, 194, 126, 0.24) !important; stroke: #5ec27e !important;
    stroke-width: 2.9px !important; stroke-linejoin: round !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card circle.thales-circle {
    fill: rgba(56, 189, 248, 0.03) !important; stroke: #38bdf8 !important;
    stroke-width: 1.9px !important; stroke-dasharray: 6 5 !important; opacity: 0.78 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card circle.circum-pab {
    fill: rgba(232, 184, 90, 0.03) !important; stroke: #e8b85a !important;
    stroke-width: 1.9px !important; stroke-dasharray: 7 5 !important; opacity: 0.78 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card path.median,
  svg.geometor-svg.median-foot-card line.median {
    stroke: #e8b85a !important; stroke-width: 2.4px !important;
    stroke-dasharray: 7 5 !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card path.perp-seg,
  svg.geometor-svg.median-foot-card line.perp-seg {
    stroke: #38bdf8 !important; stroke-width: 2.6px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card path.right-angle-glyph {
    stroke: #38bdf8 !important; stroke-width: 1.9px !important; opacity: 0.92 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card path.angle-arc {
    stroke: #e8b85a !important; stroke-width: 1.8px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card circle.angle-dot { fill: #e8b85a !important; stroke: none !important; }
  svg.geometor-svg.median-foot-card #points circle {
    fill: #e4e4e7 !important; stroke: #141416 !important; stroke-width: 1.4px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.median-foot-card #points circle.key-pt { fill: #e8b85a !important; }
  svg.geometor-svg.median-foot-card #points circle.thales-pt { fill: #38bdf8 !important; }
  svg.geometor-svg.median-foot-card #points circle.result-pt { fill: #5ec27e !important; }
  svg.geometor-svg.median-foot-card #labels text {
    fill: #e4e4e7 !important; font-weight: 600 !important;
    paint-order: stroke !important; stroke: #1a1a1e !important;
    stroke-width: 0.030 !important; stroke-linejoin: round !important;
  }
  svg.geometor-svg.median-foot-card #labels text[data-ref="side-b"],
  svg.geometor-svg.median-foot-card #labels text[data-ref="side-a2"] {
    fill: #a1a1aa !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-style: italic !important; font-weight: 400 !important;
  }
  svg.geometor-svg.median-foot-card #labels text[data-ref="delta"] {
    fill: #5ec27e !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-weight: 700 !important; stroke: #141416 !important; stroke-width: 0.032 !important;
  }
"""

    sidebar_html = """
        <div class="panel">
          <div class="panel-title">End &rarr; Start Analysis</div>
          <div class="step"><div class="step-num">1</div><div class="step-text">Assume <strong>P</strong> exists with <code>&ang;OAP = &ang;PBA</code>. By Eucl. III.32, <code>OA</code> is <span class="c-gold">tangent to (PAB)</span> at <code>A</code>.</div></div>
          <div class="step"><div class="step-num">2</div><div class="step-text">Extend <code>BP</code> to cut <code>OA</code> at <code>N</code>. Since <code>&ang;OPB = 90&deg;</code>, <strong>P</strong> lies on <span class="c-sky">&omega;<sub>OB</sub></span>, tangent to <code>OA</code> at <code>O</code>.</div></div>
          <div class="step"><div class="step-num">3</div><div class="step-text">Equal power at <code>N</code>: <code>NA&sup2; = NP&middot;NB = NO&sup2;</code> &rArr; <strong><code>N</code> is midpoint of <code>OA</code>!</strong></div></div>
        </div>
        <div class="panel">
          <div class="panel-title">3-Step Synthesis (geometor.model)</div>
          <div class="step"><div class="step-num sky">1</div><div class="step-text">Bisect <code>OA</code> (Eucl. I.10) to mark midpoint <code>N</code>.</div></div>
          <div class="step"><div class="step-num sky">2</div><div class="step-text">Draw <span class="c-gold">median BN</span> and bisect <code>OB</code> to get center <code>M</code>.</div></div>
          <div class="step"><div class="step-num sky">3</div><div class="step-text">Intersect <code>BN</code> with <span class="c-sky">(M; O)</span> to pinpoint <span class="c-green">P</span> &amp; <code>&triangle;PAB</code>.</div></div>
        </div>
        <div class="panel">
          <div class="panel-title">Witness <span style="text-transform:none;">(a = 2, b = 4 &bull; pure &#x211A;&sup2;)</span></div>
          <div class="witness-grid">
            <div class="stat"><div class="stat-k">Point P</div><div class="stat-v green">(16/17, 4/17)</div></div>
            <div class="stat"><div class="stat-k">Area &triangle;PAB</div><div class="stat-v green">32/17</div></div>
            <div class="stat"><div class="stat-k">Spread <span style="text-transform:none;">s</span></div><div class="stat-v gold">4/85</div></div>
            <div class="stat"><div class="stat-k">Quadrance <span style="text-transform:none;">BN&sup2;</span></div><div class="stat-v sky">17</div></div>
          </div>
        </div>
        <div class="panel">
          <div class="panel-title">Diagram Key</div>
          <div class="legend">
            <div class="lg-item"><span class="swatch" style="background:#e4e4e7;"></span>Right &triangle;OAB</div>
            <div class="lg-item"><span class="swatch" style="background:#5ec27e;"></span>Target &triangle;PAB</div>
            <div class="lg-item"><span class="swatch dashed" style="border-color:#e8b85a;"></span>Median / (PAB)</div>
            <div class="lg-item"><span class="swatch dashed" style="border-color:#38bdf8;"></span>Thales &omega;<sub>OB</sub></div>
          </div>
        </div>
"""

    html_doc = render_proof_card_html(
        page_title="Median Foot & Tangent Circumcircle — GEOMETOR Puzzles #02",
        kicker="GEOMETOR &bull; Puzzles &bull; #02",
        title_html="Median Foot &amp; Tangent Circumcircle",
        subtitle_html="Igor Tigerrr #4251",
        badge_html="Zero Trig &bull; Pure &#x211A; &bull; Compass &amp; Straightedge",
        svg_markup=svg_text,
        svg_css_overrides=svg_css,
        sidebar_html=sidebar_html,
        footer_formula_html=(
            '<span class="eq-green">&triangle;</span> = (ab/4) &middot; '
            '(<span class="eq-sky">OB&sup2;</span> / <span class="eq-accent">BN&sup2;</span>) = '
            '<span class="eq-green">ab<sup>3</sup> / (a&sup2; + 4b&sup2;)</span> '
            '<span style="color:#71717a; font-family:\'Fira Sans Condensed\', sans-serif; font-size:15px; margin-left:14px;">'
            '(&forall; a, b &gt; 0 &bull; verified in SymPy)</span>'
        ),
        footer_brand_html="<strong>GEOMETOR</strong> &bull; geometor.com &bull; via #Igor Tigerrr #4251",
        stage_glow_css=(
            "radial-gradient(circle at 36% 48%, rgba(94, 194, 126, 0.055), transparent 56%),\n"
            "      radial-gradient(circle at 64% 36%, rgba(232, 184, 90, 0.05), transparent 52%),"
        ),
        sidebar_width_px=405,
    )

    result: dict[str, Path] = {"svg": svg_path}
    if capture_png:
        png_path = (cards_dir or CARDS_DIR) / f"{SLUG}.png"
        with tempfile.TemporaryDirectory(prefix="geom_puzzle_02_") as tmp:
            tmp_html = Path(tmp) / "card.html"
            tmp_html.write_text(html_doc, encoding="utf-8")
            result["card"] = capture_card_png(tmp_html, png_path)
    return result


@puzzle_solution(
    SLUG,
    number=2,
    title="Median Foot & Tangent Circumcircle",
    subtitle="Igor Tigerrr #4251",
    archetype="Hidden Angle / Area — End-to-Start Radical Axis",
    field="Q",
    source="#Igor Tigerrr #4251",
    lineage=("euclid:III.31", "euclid:III.32", "euclid:III.36"),
    build_model_fn=build_model,
    render_fn=render,
)
def verify() -> dict[str, Any]:
    """Verify exact Q^2 witness, tangency, Power of a Point, and generic L2 proof."""
    model, refs = build_model()
    assert_model_exact(model)

    for name in ("O", "A", "B", "N", "M", "P", "C_PAB"):
        pt: spg.Point = refs[name]
        assert pt.x.is_rational and pt.y.is_rational

    pt_o, pt_a, pt_b, pt_n, pt_p = refs["O"], refs["A"], refs["B"], refs["N"], refs["P"]
    pt_c_pab, line_oa, circum_pab, tri_pab = (
        refs["C_PAB"],
        refs["line_oa"],
        refs["circum_pab"],
        refs["tri_pab"],
    )

    area = sp.simplify(polygon_area2(tri_pab.vertices) / 2)
    assert zero_test(area - sp.Rational(32, 17))
    assert zero_test(vertex_spread(pt_o, pt_a, pt_p) - sp.Rational(4, 85))
    assert zero_test(vertex_spread(pt_p, pt_b, pt_a) - sp.Rational(4, 85))
    assert zero_test(quadrance(pt_c_pab, pt_p) - sp.Rational(25, 4))
    assert zero_test(quadrance(pt_c_pab, pt_a) - sp.Rational(25, 4))
    assert zero_test(quadrance(pt_c_pab, pt_b) - sp.Rational(25, 4))
    tan_pts = intersect_2d(line_oa, circum_pab)
    assert len(tan_pts) == 1
    assert zero_test(tan_pts[0].x - pt_a.x) and zero_test(tan_pts[0].y - pt_a.y)
    assert zero_test(quadrance(pt_n, pt_p) * quadrance(pt_n, pt_b) - quadrance(pt_n, pt_a) ** 2)

    # L2 generic proof for all positive a, b
    a, b, t = sp.symbols("a b t", positive=True)
    go, ga, gb, gn = spg.Point(0, 0), spg.Point(a, 0), spg.Point(0, b), spg.Point(a / 2, 0)
    t_sols = [sol for sol in sp.solve((t * a / 2) ** 2 + (b * (1 - t) - b / 2) ** 2 - (b / 2) ** 2, t) if sp.simplify(sol) != 0]
    assert len(t_sols) == 1
    gp = spg.Point(sp.simplify(t_sols[0] * a / 2), sp.simplify(b * (1 - t_sols[0])))
    assert sp.simplify(line_spread(spg.Line(go, gp), spg.Line(gp, gb)) - 1) == 0
    assert sp.simplify(vertex_spread(go, ga, gp) - vertex_spread(gp, gb, ga)) == 0
    assert sp.simplify(quadrance(gn, gp) * quadrance(gn, gb) - quadrance(gn, ga) ** 2) == 0
    assert sp.simplify(signed_area2(gp, ga, gb) / 2 - a * b**3 / (a**2 + 4 * b**2)) == 0

    return {"area": sp.Rational(32, 17), "spread": sp.Rational(4, 85), "point_p": "(16/17, 4/17)"}
