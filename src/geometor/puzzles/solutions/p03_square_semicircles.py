"""Puzzle #03: Two Reflections, Zero Pi — Square & Adjacent Semicircles."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

import sympy as sp
import sympy.geometry as spg
from geometor.explorer.render import write_model_svg
from geometor.model import Model
from geometor.model.algebra import zero_test
from geometor.model.intersections import intersect_2d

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

SLUG = "03_square_semicircles"


def build_model() -> tuple[Model, dict[str, Any]]:
    """Construct the 10x10 square, orthogonal midlines, and two adjacent semicircles."""
    model = Model(name="square_semicircles_pilot03", auto_intersect=False, enable_logging=False)

    pt_a = model.set_point(sp.Integer(0), sp.Integer(0), ID="A", classes=["given"])
    pt_b = model.set_point(sp.Integer(10), sp.Integer(0), ID="B", classes=["given"])
    line_ab = model.construct_line(pt_a, pt_b, guide=True, by="Post.1")

    perp_a = erect_perpendicular(model, pt_a, pt_b, line_ab, "at_A")
    c_ab = model.construct_circle(pt_a, pt_b, guide=True, by="Post.3")
    pt_d = model.intersect(perp_a, c_ab, side_of=(pt_a, pt_b, 1), ID="D", classes=["corner-pt"], by="I.46")

    perp_b = erect_perpendicular(model, pt_b, pt_a, line_ab, "at_B")
    c_ba = model.construct_circle(pt_b, pt_a, guide=True, by="Post.3")
    pt_c = model.intersect(perp_b, c_ba, side_of=(pt_a, pt_b, 1), ID="C", classes=["corner-pt"], by="I.46")

    line_bc = model.construct_line(pt_b, pt_c, guide=True, by="Post.1")
    line_cd = model.construct_line(pt_c, pt_d, guide=True, by="Post.1")
    line_da = model.construct_line(pt_d, pt_a, guide=True, by="Post.1")

    for p1, p2 in ((pt_a, pt_b), (pt_b, pt_c), (pt_c, pt_d), (pt_d, pt_a)):
        model.construct_segment(p1, p2, classes=["square-edge"])

    pt_mb, _ = bisect_segment(model, pt_a, pt_b, line_ab, "M_b", mid_classes=["mid-pt"])
    pt_mr, _ = bisect_segment(model, pt_b, pt_c, line_bc, "M_r", mid_classes=["mid-pt"])
    pt_mt, _ = bisect_segment(model, pt_c, pt_d, line_cd, "M_t", mid_classes=["mid-pt"])
    pt_ml, _ = bisect_segment(model, pt_d, pt_a, line_da, "M_l", mid_classes=["mid-pt"])

    line_v = model.construct_line(pt_mb, pt_mt, guide=True, by="Post.1")
    line_h = model.construct_line(pt_ml, pt_mr, guide=True, by="Post.1")
    model.construct_segment(pt_mb, pt_mt, classes=["midline"])
    model.construct_segment(pt_ml, pt_mr, classes=["midline"])

    pt_o = model.intersect(line_v, line_h, ID="O", classes=["center-pt"])
    omega_t = model.construct_circle(pt_mt, pt_o, ID="omega_t", classes=["semi-arc"], by="Post.3")
    omega_r = model.construct_circle(pt_mr, pt_o, ID="omega_r", classes=["semi-arc"], by="Post.3")

    model.assert_perpendicular((pt_a, pt_b), (pt_a, pt_d), by="I.46", label="square_right_angle")
    model.assert_equal((pt_a, pt_b), (pt_b, pt_c), (pt_c, pt_d), (pt_d, pt_a), by="I.46", label="square_equal_sides")
    model.assert_perpendicular((pt_mb, pt_mt), (pt_ml, pt_mr), by="I.10", label="midlines_orthogonal")
    model.assert_equal(
        (pt_mt, pt_o),
        (pt_mt, pt_c),
        (pt_mt, pt_d),
        (pt_mr, pt_o),
        (pt_mr, pt_c),
        (pt_mr, pt_b),
        by="Def.15",
        label="semicircle_radii_equal",
    )
    model.conclude(omega_t, label="Two reflections fill exact half-square s^2/2 = 50.")

    refs: dict[str, Any] = {
        "A": pt_a,
        "B": pt_b,
        "C": pt_c,
        "D": pt_d,
        "M_b": pt_mb,
        "M_r": pt_mr,
        "M_t": pt_mt,
        "M_l": pt_ml,
        "O": pt_o,
        "omega_t": omega_t,
        "omega_r": omega_r,
    }
    return model, refs


def render(
    *,
    figures_dir: Path | None = None,
    cards_dir: Path | None = None,
    capture_png: bool = True,
) -> dict[str, Path]:
    """Export canonical Explorer SVG and 1600x900 dark-mode proof card PNG."""
    model, _ = build_model()
    assert_model_exact(model)

    ra_a = right_angle_glyph_svg(0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.58)
    extra_elements = [
        '    <path class="region-q" d="M 5 -10 L 0 -10 A 5 5 0 0 0 5 -5 Z"/>',
        '    <path class="region-q" d="M 10 -5 L 5 -5 A 5 5 0 0 0 10 0 Z"/>',
        '    <path class="region-s2" d="M 10 -5 L 5 -5 A 5 5 0 0 0 10 -10 Z"/>',
        '    <path class="region-s1" d="M 5 -10 L 10 -10 A 5 5 0 0 0 5 -5 Z"/>',
        '    <path class="ghost-s2" d="M 0 -5 L 0 -10 A 5 5 0 0 0 5 -5 Z"/>',
        '    <path class="ghost-s1" d="M 5 0 L 5 -5 A 5 5 0 0 0 10 0 Z"/>',
        ra_a,
        '    <path class="arrow-s2" fill="none" marker-end="url(#arr-gold)" d="M 8.15 -6.05 Q 5.0 -8.35 1.85 -6.05"/>',
        '    <path class="arrow-s1" fill="none" marker-end="url(#arr-green)" d="M 6.05 -8.15 Q 8.35 -5.0 6.05 -1.85"/>',
    ]

    label_overrides: dict[str, dict[str, Any]] = {
        "A": {"x": -0.46, "y": -0.44, "anchor": "end", "font_size_scale": 0.96},
        "B": {"x": 10.46, "y": -0.44, "anchor": "start", "font_size_scale": 0.96},
        "C": {"x": 10.46, "y": 10.44, "anchor": "start", "font_size_scale": 0.96},
        "D": {"x": -0.46, "y": 10.44, "anchor": "end", "font_size_scale": 0.96},
        "M_b": {"x": 5.0, "y": -0.52, "anchor": "middle", "font_size_scale": 0.88},
        "M_r": {"x": 10.52, "y": 5.0, "anchor": "start", "font_size_scale": 0.88},
        "M_t": {"x": 5.0, "y": 10.52, "anchor": "middle", "font_size_scale": 0.88},
        "M_l": {"x": -0.52, "y": 5.0, "anchor": "end", "font_size_scale": 0.88},
        "O": {"x": 4.48, "y": 4.48, "anchor": "end", "font_size_scale": 0.94},
    }
    for el in model:
        if isinstance(el, spg.Point) and model[el].guide:
            pid = model[el].ID
            if pid and pid not in label_overrides:
                label_overrides[pid] = {"hidden": True}

    extra_labels = [
        {"x": 2.95, "y": 8.05, "text": "Q₁", "anchor": "middle", "font_size_scale": 1.25, "ref": "lbl-q"},
        {"x": 8.05, "y": 2.95, "text": "Q₂", "anchor": "middle", "font_size_scale": 1.25, "ref": "lbl-q"},
        {"x": 6.18, "y": 9.02, "text": "S₁", "anchor": "middle", "font_size_scale": 1.05, "ref": "lbl-s1"},
        {"x": 9.02, "y": 6.18, "text": "S₂", "anchor": "middle", "font_size_scale": 1.05, "ref": "lbl-s2"},
        {"x": 1.05, "y": 6.12, "text": "S₂′", "anchor": "middle", "font_size_scale": 0.92, "ref": "lbl-s2g"},
        {"x": 6.12, "y": 1.05, "text": "S₁′", "anchor": "middle", "font_size_scale": 0.92, "ref": "lbl-s1g"},
        {"x": 5.0, "y": -1.16, "text": "10 cm", "anchor": "middle", "font_size_scale": 1.02, "ref": "lbl-dim"},
    ]

    svg_path = (figures_dir or FIGURES_DIR) / f"{SLUG}.svg"
    write_model_svg(
        model,
        svg_path,
        view_box=(-1.6, -11.4, 13.2, 13.0),
        theme="dark",
        graphic_id=SLUG,
        classes=["sq-semi-card"],
        include_style=True,
        embed_model_json=False,
        clip_lines=True,
        three_vertex_segments=True,
        smart_labels=True,
        segment_markers=False,
        ref_width_px=640.0,
        label_overrides=label_overrides,
        extra_labels=extra_labels,
        extra_elements=extra_elements,
        aria_label="Two Reflections, Zero Pi — square and adjacent semicircles dissection proof",
    )

    svg_text = svg_path.read_text(encoding="utf-8")
    extra_defs = (
        '    <clipPath id="square-interior">'
        '<rect x="-0.08" y="-10.08" width="10.16" height="10.16"/>'
        "</clipPath>\n"
        '    <marker id="arr-gold" viewBox="0 0 10 10" refX="7.5" refY="5" '
        'markerWidth="0.46" markerHeight="0.46" markerUnits="userSpaceOnUse" orient="auto">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8b85a"/></marker>\n'
        '    <marker id="arr-green" viewBox="0 0 10 10" refX="7.5" refY="5" '
        'markerWidth="0.46" markerHeight="0.46" markerUnits="userSpaceOnUse" orient="auto">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#5ec27e"/></marker>\n'
        "  </defs>"
    )
    svg_text = svg_text.replace("  </defs>", extra_defs, 1)

    region_lines = [
        line for line in svg_text.splitlines()
        if any(k in line for k in ('class="region-', 'class="ghost-'))
    ]
    if region_lines:
        filtered = [line for line in svg_text.splitlines() if line not in region_lines]
        rebuilt: list[str] = []
        for line in filtered:
            rebuilt.append(line)
            if line.strip() == '<g data-layer="graphics" id="graphics">':
                rebuilt.extend(region_lines)
        svg_text = "\n".join(rebuilt) + "\n"

    svg_css = """
  svg.geometor-svg.sq-semi-card {
    --geom-canvas-bg: #1a1a1e;
    --geom-label-halo: #1a1a1e;
  }
  svg.geometor-svg.sq-semi-card .guide,
  svg.geometor-svg.sq-semi-card #points circle.guide { display: none !important; }
  svg.geometor-svg.sq-semi-card path.region-q { fill: rgba(56, 189, 248, 0.34) !important; stroke: none !important; }
  svg.geometor-svg.sq-semi-card path.region-s2 { fill: rgba(232, 184, 90, 0.42) !important; stroke: none !important; }
  svg.geometor-svg.sq-semi-card path.region-s1 { fill: rgba(94, 194, 126, 0.42) !important; stroke: none !important; }
  svg.geometor-svg.sq-semi-card path.ghost-s2 {
    fill: rgba(232, 184, 90, 0.11) !important; stroke: #e8b85a !important;
    stroke-width: 1.8px !important; stroke-dasharray: 5 5 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card path.ghost-s1 {
    fill: rgba(94, 194, 126, 0.11) !important; stroke: #5ec27e !important;
    stroke-width: 1.8px !important; stroke-dasharray: 5 5 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card path.square-edge,
  svg.geometor-svg.sq-semi-card line.square-edge {
    stroke: #e4e4e7 !important; stroke-width: 2.8px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card path.midline,
  svg.geometor-svg.sq-semi-card line.midline {
    stroke: #a1a1aa !important; stroke-width: 1.7px !important;
    stroke-dasharray: 6 6 !important; opacity: 0.78 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card circle.semi-arc {
    fill: none !important; stroke: #fafafa !important; stroke-width: 2.5px !important;
    vector-effect: non-scaling-stroke !important; clip-path: url(#square-interior);
  }
  svg.geometor-svg.sq-semi-card path.right-angle-glyph {
    stroke: #a1a1aa !important; stroke-width: 1.8px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card path.arrow-s2 {
    stroke: #e8b85a !important; stroke-width: 2.4px !important;
    stroke-dasharray: 6 4 !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card path.arrow-s1 {
    stroke: #5ec27e !important; stroke-width: 2.4px !important;
    stroke-dasharray: 6 4 !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card #points circle {
    fill: #e4e4e7 !important; stroke: #141416 !important; stroke-width: 1.4px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.sq-semi-card #points circle.mid-pt { fill: #a1a1aa !important; }
  svg.geometor-svg.sq-semi-card #points circle.center-pt { fill: #38bdf8 !important; }
  svg.geometor-svg.sq-semi-card #labels text {
    fill: #e4e4e7 !important; font-weight: 600 !important;
    paint-order: stroke !important; stroke: #1a1a1e !important;
    stroke-width: 0.08 !important; stroke-linejoin: round !important;
  }
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-q"] {
    fill: #bae6fd !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-weight: 700 !important; stroke: #141416 !important; stroke-width: 0.08 !important;
  }
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-s2"],
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-s2g"] {
    fill: #fde68a !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-weight: 700 !important; stroke: #141416 !important; stroke-width: 0.08 !important;
  }
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-s1"],
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-s1g"] {
    fill: #bbf7d0 !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-weight: 700 !important; stroke: #141416 !important; stroke-width: 0.08 !important;
  }
  svg.geometor-svg.sq-semi-card #labels text[data-ref="lbl-dim"] {
    fill: #a1a1aa !important; font-family: ui-monospace, 'DejaVu Sans Mono', monospace !important;
    font-weight: 700 !important;
  }
"""

    sidebar_html = """
        <div class="panel">
          <div class="panel-title">2-Move Mirror Dissection</div>
          <div class="step"><div class="step-num sky">1</div><div class="step-text">Bisect all four sides (Eucl. I.10) to split the square into four <code>5&times;5</code> quadrants meeting at <code>O</code>.</div></div>
          <div class="step"><div class="step-num">2</div><div class="step-text">Reflect <span class="c-gold">S<sub>2</sub></span> across <code>x = 5</code>. Since <code>&omega;<sub>t</sub></code> is symmetric about <code>x = 5</code>, it lands identically in <span class="c-gold">S<sub>2</sub>&prime;</span>.</div></div>
          <div class="step"><div class="step-num green">3</div><div class="step-text">Reflect <span class="c-green">S<sub>1</sub></span> across <code>y = 5</code>. Since <code>&omega;<sub>r</sub></code> is symmetric about <code>y = 5</code>, it lands identically in <span class="c-green">S<sub>1</sub>&prime;</span>.</div></div>
        </div>
        <div class="panel">
          <div class="panel-title">After Both Reflections</div>
          <div class="after-wrap">
            <div class="mini-grid">
              <div class="mg-cell filled-tl"><span>Q<sub>1</sub> + S<sub>2</sub>&prime;</span><span style="color:#fde68a;">25</span></div>
              <div class="mg-cell empty">0</div>
              <div class="mg-cell empty">0</div>
              <div class="mg-cell filled-br"><span>Q<sub>2</sub> + S<sub>1</sub>&prime;</span><span style="color:#bbf7d0;">25</span></div>
            </div>
            <div class="after-note">
              Two full quadrants filled, two empty &mdash; <strong>exact half of the square</strong>, without ever computing an arc area or &pi;.
              <div class="after-eq">2 / 4 = 1/2 &times; 100 = 50 cm&sup2;</div>
            </div>
          </div>
        </div>
        <div class="panel">
          <div class="panel-title">Symbolic Verification <span style="text-transform:none;">(s = 10 &bull; pure &#x2124;&sup2;)</span></div>
          <div class="witness-grid">
            <div class="stat"><div class="stat-k">Side <span style="text-transform:none;">s</span></div><div class="stat-v">10 cm</div></div>
            <div class="stat"><div class="stat-k">Quadrant</div><div class="stat-v">25 cm&sup2;</div></div>
            <div class="stat"><div class="stat-k">Shaded Area</div><div class="stat-v sky">50 cm&sup2;</div></div>
            <div class="stat"><div class="stat-k"><span style="text-transform:none;">&pi;</span> Terms</div><div class="stat-v green">Cancel (0)</div></div>
          </div>
        </div>
"""

    html_doc = render_proof_card_html(
        page_title="Two Reflections, Zero π — GEOMETOR Puzzles #03",
        kicker="GEOMETOR &bull; Puzzles &bull; #03",
        title_html="Two Reflections, Zero &pi;",
        subtitle_html="Square &amp; Adjacent Semicircles",
        badge_html='Zero Trig &bull; Zero <span style="text-transform:none;">&pi;</span> &bull; Pure Dissection',
        badge_color="#38bdf8",
        badge_bg="rgba(56, 189, 248, 0.10)",
        badge_border="rgba(56, 189, 248, 0.42)",
        svg_markup=svg_text,
        svg_css_overrides=svg_css,
        sidebar_html=sidebar_html,
        footer_formula_html=(
            'Area = (<span class="eq-sky">Q<sub>1</sub></span> + <span class="eq-gold">S<sub>2</sub></span>) + '
            '(<span class="eq-sky">Q<sub>2</sub></span> + <span class="eq-green">S<sub>1</sub></span>) = '
            '2 &middot; (s/2)&sup2; = <span class="eq-sky">s&sup2;/2 = 50 cm&sup2;</span> '
            '<span style="color:#71717a; font-family:\'Fira Sans Condensed\', sans-serif; font-size:15px; margin-left:14px;">'
            '(&forall; s &gt; 0 &bull; zero &pi;, zero trig)</span>'
        ),
        footer_brand_html="<strong>GEOMETOR</strong> &bull; geometor.com &bull; Puzzle #03",
        stage_glow_css=(
            "radial-gradient(circle at 33% 44%, rgba(56, 189, 248, 0.055), transparent 56%),\n"
            "      radial-gradient(circle at 60% 34%, rgba(232, 184, 90, 0.045), transparent 52%),"
        ),
        sidebar_width_px=415,
    )

    result: dict[str, Path] = {"svg": svg_path}
    if capture_png:
        png_path = (cards_dir or CARDS_DIR) / f"{SLUG}.png"
        with tempfile.TemporaryDirectory(prefix="geom_puzzle_03_") as tmp:
            tmp_html = Path(tmp) / "card.html"
            tmp_html.write_text(html_doc, encoding="utf-8")
            result["card"] = capture_card_png(tmp_html, png_path)
    return result


@puzzle_solution(
    SLUG,
    number=3,
    title="Two Reflections, Zero Pi",
    subtitle="Square & Adjacent Semicircles",
    archetype="Curvilinear Area — Mirror Reflection Dissection",
    field="Z",
    source="Classic Square & Semicircles",
    lineage=("euclid:I.10", "euclid:I.46"),
    build_model_fn=build_model,
    render_fn=render,
)
def verify() -> dict[str, Any]:
    """Verify Z^2 purity, intersections, zero-pi dissection, and inclusion-exclusion check."""
    model, refs = build_model()
    assert_model_exact(model)

    for name in ("A", "B", "C", "D", "M_b", "M_r", "M_t", "M_l", "O"):
        pt: spg.Point = refs[name]
        assert pt.x.is_integer and pt.y.is_integer

    inter = intersect_2d(refs["omega_t"], refs["omega_r"])
    inter_set = {(sp.simplify(p.x), sp.simplify(p.y)) for p in inter}
    assert inter_set == {(sp.Integer(5), sp.Integer(5)), (sp.Integer(10), sp.Integer(10))}

    s, q_var = sp.symbols("s Q", positive=True)
    r = s / 2
    assert sp.simplify(2 * (q_var + (r**2 - q_var)) - s**2 / 2) == 0

    x, y = sp.symbols("x y", real=True)
    wt_eq = (x - s / 2) ** 2 + (y - s) ** 2 - r**2
    assert sp.simplify(wt_eq.subs({x: s - x}) - wt_eq) == 0
    wr_eq = (x - s) ** 2 + (y - s / 2) ** 2 - r**2
    assert sp.simplify(wr_eq.subs({y: s - y}) - wr_eq) == 0

    semicircle = sp.pi * r**2 / 2
    lens = 2 * (sp.pi * r**2 / 4) - r**2
    blue_ie = sp.simplify(2 * semicircle - 2 * lens)
    assert sp.simplify(blue_ie - s**2 / 2) == 0
    assert zero_test(blue_ie.subs(s, sp.Integer(10)) - sp.Integer(50))

    return {"area": sp.Integer(50), "formula": "s**2/2", "pi_terms": 0}
