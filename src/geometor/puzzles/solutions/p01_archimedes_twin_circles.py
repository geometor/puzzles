"""Puzzle #01: Archimedes' Twin Circles of the Arbelos (Book of Lemmas, Prop. 5)."""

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
from geometor.model.invariants import quadrance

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

SLUG = "01_archimedes_twin_circles"


def build_model() -> tuple[Model, dict[str, Any]]:
    """Construct Archimedes' Twin Circles using pure compass and straightedge."""
    model = Model(name="archimedes_twin_circles", auto_intersect=False, enable_logging=False)

    p0 = model.set_point(sp.Integer(-2), sp.Integer(0), ID="P_0", classes=["given"])
    d = model.set_point(sp.Integer(0), sp.Integer(0), ID="D", classes=["given", "divider-pt"])
    p1 = model.set_point(sp.Integer(4), sp.Integer(0), ID="P_1", classes=["given"])

    line_base = model.construct_line(p0, p1, guide=True, by="Post.1")
    model.construct_segment(p0, p1, classes=["arbelos"])

    o1, perp_o1 = bisect_segment(model, p0, d, line_base, "O_1", mid_classes=["arbelos-pt"])
    omega_1 = model.construct_circle(o1, d, ID="omega_1", classes=["arbelos"], by="Post.3")
    k1 = model.intersect(perp_o1, omega_1, side_of=(p0, p1, 1), ID="K_1", classes=["harmonic-pt"])

    o2, perp_o2 = bisect_segment(model, d, p1, line_base, "O_2", mid_classes=["arbelos-pt"])
    omega_2 = model.construct_circle(o2, d, ID="omega_2", classes=["arbelos"], by="Post.3")
    k2 = model.intersect(perp_o2, omega_2, side_of=(p0, p1, 1), ID="K_2", classes=["harmonic-pt"])

    o, _ = bisect_segment(model, p0, p1, line_base, "O", mid_classes=["arbelos-pt"])
    omega = model.construct_circle(o, p0, ID="omega", classes=["arbelos"], by="Post.3")

    line_d = erect_perpendicular(model, d, o1, line_base, "D")
    c = model.intersect(line_d, omega, side_of=(p0, p1, 1), ID="C", classes=["divider-pt"])
    model.construct_segment(d, c, classes=["divider"])

    model.construct_segment(o1, k1, classes=["harmonic-leg"])
    model.construct_segment(o2, k2, classes=["harmonic-leg"])

    line_o1_k2 = model.construct_line(o1, k2, guide=True, by="Post.1")
    line_o2_k1 = model.construct_line(o2, k1, guide=True, by="Post.1")
    model.construct_segment(o1, k2, classes=["harmonic-key"])
    model.construct_segment(o2, k1, classes=["harmonic-key"])

    h = model.intersect(line_o1_k2, line_d, ID="H", classes=["harmonic-pt"])
    h2_candidates = intersect_2d(line_o2_k1, line_d)
    if len(h2_candidates) != 1 or not (
        zero_test(h.x - h2_candidates[0].x) and zero_test(h.y - h2_candidates[0].y)
    ):
        msg = "Crossed ladders failed to concur on divider DC"
        raise AssertionError(msg)

    gamma_r = model.construct_circle(d, h, ID="gamma_r", classes=["transfer-circle"], by="Post.3")
    ma = model.intersect(gamma_r, line_base, between=(p0, d), ID="M_A", classes=["harmonic-pt"])
    mb = model.intersect(gamma_r, line_base, between=(d, p1), ID="M_B", classes=["harmonic-pt"])

    line_a = erect_perpendicular(model, ma, d, line_base, "MA")
    alpha = model.construct_circle(o1, mb, ID="alpha", classes=["locus-arc"], by="Post.3")
    ca = model.intersect(line_a, alpha, side_of=(p0, p1, 1), ID="C_A", classes=["twin-a-pt"])
    model.construct_segment(ma, ca, classes=["locus-line"])
    ray_o1_ca = model.construct_line(o1, ca, guide=True, by="Post.1")
    ta1 = model.intersect(ray_o1_ca, omega_1, on_ray=(o1, ca), ID="T_A1", guide=True)
    circle_a = model.construct_circle(ca, ta1, ID="A", classes=["twin-a"], by="Post.3")

    line_b = erect_perpendicular(model, mb, d, line_base, "MB")
    beta = model.construct_circle(o2, ma, ID="beta", classes=["locus-arc"], by="Post.3")
    cb = model.intersect(line_b, beta, side_of=(p0, p1, 1), ID="C_B", classes=["twin-b-pt"])
    model.construct_segment(mb, cb, classes=["locus-line"])
    ray_o2_cb = model.construct_line(o2, cb, guide=True, by="Post.1")
    tb2 = model.intersect(ray_o2_cb, omega_2, on_ray=(o2, cb), ID="T_B2", guide=True)
    circle_b = model.construct_circle(cb, tb2, ID="B", classes=["twin-b"], by="Post.3")

    refs: dict[str, Any] = {
        "P_0": p0,
        "D": d,
        "P_1": p1,
        "O_1": o1,
        "O_2": o2,
        "O": o,
        "K_1": k1,
        "K_2": k2,
        "C": c,
        "H": h,
        "M_A": ma,
        "M_B": mb,
        "C_A": ca,
        "C_B": cb,
        "T_A1": ta1,
        "T_B2": tb2,
        "line_d": line_d,
        "omega_1": omega_1,
        "omega_2": omega_2,
        "omega": omega,
        "circle_A": circle_a,
        "circle_B": circle_b,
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

    ca: spg.Point = refs["C_A"]
    cb: spg.Point = refs["C_B"]
    ca_x, ca_y = float(ca.x.evalf()), float(ca.y.evalf())
    cb_x, cb_y = float(cb.x.evalf()), float(cb.y.evalf())

    label_overrides: dict[str, dict[str, Any]] = {
        "C_A": {"hidden": True},
        "C_B": {"hidden": True},
        "T_A1": {"hidden": True},
        "T_B2": {"hidden": True},
        "P_0": {"x": -2.0, "y": -0.26, "anchor": "middle", "font_size_scale": 0.90},
        "O_1": {"x": -1.12, "y": -0.26, "anchor": "middle", "font_size_scale": 0.90},
        "M_A": {"x": -0.64, "y": -0.26, "anchor": "middle", "font_size_scale": 0.84},
        "D": {"x": 0.0, "y": -0.26, "anchor": "middle", "font_size_scale": 0.92},
        "M_B": {"x": 0.64, "y": -0.26, "anchor": "middle", "font_size_scale": 0.84},
        "O": {"x": 1.12, "y": -0.26, "anchor": "middle", "font_size_scale": 0.90},
        "O_2": {"x": 2.0, "y": -0.26, "anchor": "middle", "font_size_scale": 0.90},
        "P_1": {"x": 4.0, "y": -0.26, "anchor": "middle", "font_size_scale": 0.90},
        "K_1": {"x": -1.22, "y": 1.14, "anchor": "end", "font_size_scale": 0.90},
        "K_2": {"x": 2.0, "y": 2.24, "anchor": "middle", "font_size_scale": 0.90},
        "H": {"x": 0.22, "y": 0.80, "anchor": "start", "font_size_scale": 0.90},
        "C": {"x": 0.0, "y": 3.06, "anchor": "middle", "font_size_scale": 0.92},
    }
    for el in model:
        if isinstance(el, spg.Point) and model[el].guide:
            pid = model[el].ID
            if pid and pid not in label_overrides:
                label_overrides[pid] = {"hidden": True}

    extra_labels = [
        {"x": ca_x, "y": ca_y, "text": "A", "anchor": "middle", "font_size_scale": 1.75, "ref": "A"},
        {"x": cb_x, "y": cb_y, "text": "B", "anchor": "middle", "font_size_scale": 1.75, "ref": "B"},
    ]
    ra_d = right_angle_glyph_svg(0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.19)

    svg_path = (figures_dir or FIGURES_DIR) / f"{SLUG}.svg"
    write_model_svg(
        model,
        svg_path,
        view_box=(-2.82, -3.35, 7.64, 4.30),
        theme="dark",
        graphic_id=SLUG,
        classes=["twin-circles-card"],
        include_style=True,
        embed_model_json=False,
        clip_lines=True,
        three_vertex_segments=True,
        smart_labels=True,
        segment_markers=False,
        ref_width_px=760.0,
        label_overrides=label_overrides,
        extra_labels=extra_labels,
        extra_elements=[ra_d],
        aria_label="Archimedes' Twin Circles — pure compass and straightedge construction",
    )

    svg_text = svg_path.read_text(encoding="utf-8")
    clip_def = (
        '    <clipPath id="upper-half-plane">'
        '<rect x="-5" y="-6" width="12" height="6.03"/>'
        "</clipPath>\n  </defs>"
    )
    svg_text = svg_text.replace("  </defs>", clip_def, 1)

    svg_css = """
  svg.geometor-svg.twin-circles-card {
    --geom-canvas-bg: #1a1a1e;
    --geom-label-halo: #1a1a1e;
  }
  svg.geometor-svg.twin-circles-card .guide,
  svg.geometor-svg.twin-circles-card #points circle.guide { display: none !important; }
  svg.geometor-svg.twin-circles-card circle.arbelos {
    fill: none !important; stroke: #e4e4e7 !important; stroke-width: 2.6px !important;
    vector-effect: non-scaling-stroke !important; clip-path: url(#upper-half-plane);
  }
  svg.geometor-svg.twin-circles-card path.arbelos,
  svg.geometor-svg.twin-circles-card line.arbelos {
    stroke: #e4e4e7 !important; stroke-width: 2.6px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card path.divider,
  svg.geometor-svg.twin-circles-card line.divider {
    stroke: #38bdf8 !important; stroke-width: 3.1px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card path.right-angle-glyph {
    stroke: #38bdf8 !important; stroke-width: 1.7px !important; opacity: 0.85 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card path.harmonic-key,
  svg.geometor-svg.twin-circles-card line.harmonic-key {
    stroke: #e8b85a !important; stroke-width: 2.3px !important;
    stroke-dasharray: 8 6 !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card path.harmonic-leg,
  svg.geometor-svg.twin-circles-card line.harmonic-leg {
    stroke: #e8b85a !important; stroke-width: 1.5px !important;
    stroke-dasharray: 3 5 !important; opacity: 0.50 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card circle.transfer-circle {
    fill: rgba(232, 184, 90, 0.04) !important; stroke: #e8b85a !important;
    stroke-width: 2.0px !important; opacity: 0.88 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card circle.locus-arc {
    fill: none !important; stroke: #a78bfa !important; stroke-width: 1.8px !important;
    stroke-dasharray: 6 6 !important; opacity: 0.62 !important;
    vector-effect: non-scaling-stroke !important; clip-path: url(#upper-half-plane);
  }
  svg.geometor-svg.twin-circles-card path.locus-line,
  svg.geometor-svg.twin-circles-card line.locus-line {
    stroke: #a78bfa !important; stroke-width: 1.7px !important;
    stroke-dasharray: 5 5 !important; opacity: 0.68 !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card circle.twin-a {
    fill: rgba(251, 113, 133, 0.24) !important; stroke: #fb7185 !important;
    stroke-width: 3.2px !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card circle.twin-b {
    fill: rgba(94, 194, 126, 0.24) !important; stroke: #5ec27e !important;
    stroke-width: 3.2px !important; vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card #points circle {
    fill: #e4e4e7 !important; stroke: #141416 !important; stroke-width: 1.4px !important;
    vector-effect: non-scaling-stroke !important;
  }
  svg.geometor-svg.twin-circles-card #points circle.harmonic-pt { fill: #e8b85a !important; }
  svg.geometor-svg.twin-circles-card #points circle.divider-pt { fill: #38bdf8 !important; }
  svg.geometor-svg.twin-circles-card #points circle.twin-a-pt { fill: #fb7185 !important; }
  svg.geometor-svg.twin-circles-card #points circle.twin-b-pt { fill: #5ec27e !important; }
  svg.geometor-svg.twin-circles-card #labels text {
    fill: #e4e4e7 !important; font-weight: 600 !important;
    paint-order: stroke !important; stroke: #1a1a1e !important;
    stroke-width: 0.025 !important; stroke-linejoin: round !important;
  }
  svg.geometor-svg.twin-circles-card #labels text[data-ref="A"] {
    fill: #fb7185 !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-style: italic !important; font-weight: 700 !important;
    stroke: #141416 !important; stroke-width: 0.032 !important;
  }
  svg.geometor-svg.twin-circles-card #labels text[data-ref="B"] {
    fill: #5ec27e !important; font-family: 'DejaVu Serif', Georgia, serif !important;
    font-style: italic !important; font-weight: 700 !important;
    stroke: #141416 !important; stroke-width: 0.032 !important;
  }
"""

    sidebar_html = """
        <div class="panel">
          <div class="panel-title">5-Step Construction (No Compass Transfers)</div>
          <div class="step"><div class="step-num">1</div><div class="step-text">Bisect <code>P<sub>0</sub>D</code>, <code>DP<sub>1</sub></code>, <code>P<sub>0</sub>P<sub>1</sub></code> to draw the <strong>three semicircles</strong> and zeniths <code>K<sub>1</sub></code>, <code>K<sub>2</sub></code>.</div></div>
          <div class="step"><div class="step-num">2</div><div class="step-text">Erect the <span class="c-sky">divider DC</span> perpendicular to the base at <code>D</code>.</div></div>
          <div class="step"><div class="step-num">3</div><div class="step-text"><span class="c-gold">Crossed-ladders key:</span> draw <code>O<sub>1</sub>K<sub>2</sub></code> &amp; <code>O<sub>2</sub>K<sub>1</sub></code>. Both cut <code>DC</code> at <code>H</code> with height <code>r = r<sub>1</sub>r<sub>2</sub>/(r<sub>1</sub>+r<sub>2</sub>)</code>.</div></div>
          <div class="step"><div class="step-num">4</div><div class="step-text">Circle <code>(D; H)</code> transfers <code>r</code> to baseline points <code>M<sub>A</sub></code> and <code>M<sub>B</sub></code>.</div></div>
          <div class="step"><div class="step-num">5</div><div class="step-text">Intersect <span class="c-violet">verticals at M<sub>A</sub>, M<sub>B</sub></span> with arcs <code>(O<sub>1</sub>; M<sub>B</sub>)</code> &amp; <code>(O<sub>2</sub>; M<sub>A</sub>)</code> to pinpoint <span class="c-rose">A</span> &amp; <span class="c-green">B</span>.</div></div>
        </div>
        <div class="panel">
          <div class="panel-title">Exact Witness <span style="text-transform:none;">(r<sub>1</sub> = 1, r<sub>2</sub> = 2)</span></div>
          <div class="witness-grid">
            <div class="stat"><div class="stat-k">Radius <span style="text-transform:none;">r<sub>A</sub></span></div><div class="stat-v rose">2/3</div></div>
            <div class="stat"><div class="stat-k">Radius <span style="text-transform:none;">r<sub>B</sub></span></div><div class="stat-v green">2/3</div></div>
            <div class="stat"><div class="stat-k">Quadrance <span style="text-transform:none;">r&sup2;</span></div><div class="stat-v gold">4/9</div></div>
            <div class="stat"><div class="stat-k">All 6 Tangencies</div><div class="stat-v gold">Exact &check;</div></div>
          </div>
        </div>
        <div class="panel">
          <div class="panel-title">Diagram Key</div>
          <div class="legend">
            <div class="lg-item"><span class="swatch" style="background:#e4e4e7;"></span>Arbelos</div>
            <div class="lg-item"><span class="swatch" style="background:#38bdf8;"></span>Divider DC</div>
            <div class="lg-item"><span class="swatch dashed" style="border-color:#e8b85a;"></span>Crossed ladders</div>
            <div class="lg-item"><span class="swatch dashed" style="border-color:#a78bfa;"></span>Center loci</div>
            <div class="lg-item"><span class="swatch" style="background:#fb7185;"></span>Circle A</div>
            <div class="lg-item"><span class="swatch" style="background:#5ec27e;"></span>Circle B</div>
          </div>
        </div>
"""

    html_doc = render_proof_card_html(
        page_title="Archimedes' Twin Circles — GEOMETOR Puzzles #01",
        kicker="GEOMETOR &bull; Puzzles &bull; #01",
        title_html="Archimedes&rsquo; Twin Circles",
        subtitle_html="Book of Lemmas, Prop. 5",
        badge_html="Zero Trig &bull; Zero Decimals &bull; Compass &amp; Straightedge",
        svg_markup=svg_text,
        svg_css_overrides=svg_css,
        sidebar_html=sidebar_html,
        footer_formula_html=(
            '<span class="eq-rose">r<sub>A</sub></span> = <span class="eq-green">r<sub>B</sub></span> = '
            '<span class="eq-accent">(r<sub>1</sub> &middot; r<sub>2</sub>) / (r<sub>1</sub> + r<sub>2</sub>)</span> '
            '&nbsp;&rArr;&nbsp; <strong>A = B</strong> '
            '<span style="color:#71717a; font-family:\'Fira Sans Condensed\', sans-serif; font-size:15px; margin-left:14px;">'
            '(&forall; r<sub>1</sub>, r<sub>2</sub> &gt; 0 &bull; verified in SymPy)</span>'
        ),
        footer_brand_html="<strong>GEOMETOR</strong> &bull; geometor.com &bull; via #Igor Tigerrr #4252",
        sidebar_width_px=380,
    )

    result: dict[str, Path] = {"svg": svg_path}
    if capture_png:
        png_path = (cards_dir or CARDS_DIR) / f"{SLUG}.png"
        with tempfile.TemporaryDirectory(prefix="geom_puzzle_01_") as tmp:
            tmp_html = Path(tmp) / "card.html"
            tmp_html.write_text(html_doc, encoding="utf-8")
            result["card"] = capture_card_png(tmp_html, png_path)
    return result


@puzzle_solution(
    SLUG,
    number=1,
    title="Archimedes' Twin Circles of the Arbelos",
    subtitle="Book of Lemmas, Prop. 5",
    archetype="Implicit Tangency — Analysis to Crossed-Ladders Synthesis",
    field="Q(sqrt(2), sqrt(3))",
    source="#Igor Tigerrr #4252",
    lineage=("archimedes:book_of_lemmas/prop_05", "pappus:synagoge/book_04/prop_14_18_arbelos"),
    build_model_fn=build_model,
    render_fn=render,
)
def verify() -> dict[str, Any]:
    """Verify exact zero-float coordinates, all 6 tangencies, and generic L2 identity."""
    model, refs = build_model()
    assert_model_exact(model)

    ca, cb = refs["C_A"], refs["C_B"]
    ta1, tb2 = refs["T_A1"], refs["T_B2"]
    d, h = refs["D"], refs["H"]
    circle_a, circle_b = refs["circle_A"], refs["circle_B"]
    omega_1, omega_2, omega = refs["omega_1"], refs["omega_2"], refs["omega"]
    line_d = refs["line_d"]

    expected_q = sp.Rational(4, 9)
    assert zero_test(quadrance(ca, ta1) - expected_q)
    assert zero_test(quadrance(cb, tb2) - expected_q)
    assert zero_test(quadrance(d, h) - expected_q)
    assert zero_test(circle_a.radius - sp.Rational(2, 3))
    assert zero_test(circle_b.radius - sp.Rational(2, 3))

    for label, s1, s2 in (
        ("A ∩ DC", circle_a, line_d),
        ("A ∩ ω₁", circle_a, omega_1),
        ("A ∩ ω", circle_a, omega),
        ("B ∩ DC", circle_b, line_d),
        ("B ∩ ω₂", circle_b, omega_2),
        ("B ∩ ω", circle_b, omega),
    ):
        pts = intersect_2d(s1, s2)
        assert len(pts) == 1, f"{label} expected 1 tangency point, got {len(pts)}"

    # L2 generic proof for all positive r1, r2
    r1, r2 = sp.symbols("r1 r2", positive=True)
    big_r = r1 + r2
    r_expr = r1 * r2 / (r1 + r2)
    assert sp.simplify((-r_expr + r1) ** 2 + (2 * sp.sqrt(r1 * r_expr)) ** 2 - (r1 + r_expr) ** 2) == 0
    assert sp.simplify((-r_expr - (r2 - r1)) ** 2 + (2 * sp.sqrt(r1 * r_expr)) ** 2 - (big_r - r_expr) ** 2) == 0
    assert sp.simplify((r_expr - r2) ** 2 + (2 * sp.sqrt(r2 * r_expr)) ** 2 - (r2 + r_expr) ** 2) == 0
    assert sp.simplify((r_expr - (r2 - r1)) ** 2 + (2 * sp.sqrt(r2 * r_expr)) ** 2 - (big_r - r_expr) ** 2) == 0

    return {"radius": sp.Rational(2, 3), "quadrance": expected_q, "generic_r": str(r_expr), "tangencies": 6}
