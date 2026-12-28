"""Shared 1600x900 obsidian dark-mode proof card builder and Chromium capture."""

from __future__ import annotations

import subprocess
from pathlib import Path

__all__ = [
    "CARD_HEIGHT",
    "CARD_WIDTH",
    "capture_card_png",
    "render_proof_card_html",
]

CARD_WIDTH = 1600
CARD_HEIGHT = 900
_STUDIO_PYTHON = Path("/home/phi/PROJECTS/photon-platform/studio/.venv/bin/python")


def render_proof_card_html(
    *,
    page_title: str,
    kicker: str,
    title_html: str,
    subtitle_html: str,
    badge_html: str,
    svg_markup: str,
    svg_css_overrides: str,
    sidebar_html: str,
    footer_formula_html: str,
    footer_brand_html: str,
    badge_color: str = "#e8b85a",
    badge_bg: str = "rgba(232, 184, 90, 0.10)",
    badge_border: str = "rgba(232, 184, 90, 0.42)",
    stage_glow_css: str = (
        "radial-gradient(circle at 38% 44%, rgba(232, 184, 90, 0.055), transparent 58%),\n"
        "      radial-gradient(circle at 75% 30%, rgba(94, 194, 126, 0.045), transparent 50%),"
    ),
    sidebar_width_px: int = 405,
) -> str:
    """Wrap a canonical Explorer SVG inside the GEOMETOR 1600x900 proof card layout.

    Args:
        page_title: HTML ``<title>`` value.
        kicker: Small uppercase kicker label above the card title.
        title_html: Main card heading markup.
        subtitle_html: Muted inline subtitle beside the heading.
        badge_html: Right-hand status badge markup.
        svg_markup: Raw SVG XML produced by :func:`geometor.explorer.render.write_model_svg`.
        svg_css_overrides: Per-puzzle CSS rules targeting the embedded SVG classes.
        sidebar_html: Inner HTML for the right-hand explanation/witness panels.
        footer_formula_html: Left-aligned footer equation markup.
        footer_brand_html: Right-aligned brand/credit markup.
        badge_color: Badge foreground color.
        badge_bg: Badge background fill.
        badge_border: Badge border color.
        stage_glow_css: Subtle radial background gradients.
        sidebar_width_px: Pixel width of the right-hand sidebar column.

    Returns:
        Complete standalone HTML document string.
    """
    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<title>{page_title}</title>
<style>
  @font-face {{
    font-family: 'Fira Sans Condensed';
    src: local('Fira Sans Condensed'), local('Fira Sans'), local('DejaVu Sans');
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {CARD_WIDTH}px;
    height: {CARD_HEIGHT}px;
    overflow: hidden;
    background: #141416;
    color: #e4e4e7;
    font-family: 'Fira Sans Condensed', 'Fira Sans', 'Liberation Sans', 'DejaVu Sans', sans-serif;
  }}
  .card {{
    width: {CARD_WIDTH}px;
    height: {CARD_HEIGHT}px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 26px 42px 22px 42px;
    background:
      {stage_glow_css}
      #141416;
    border: 1px solid #27272a;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 14px;
    border-bottom: 1px solid #27272a;
  }}
  .kicker {{
    font-size: 13px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #e8b85a;
    font-weight: 700;
    margin-bottom: 5px;
  }}
  .title {{
    font-size: 38px;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: #fafafa;
    line-height: 1.06;
  }}
  .subtitle {{
    font-size: 18px;
    color: #a1a1aa;
    font-weight: 400;
    margin-left: 14px;
  }}
  .badge {{
    font-family: ui-monospace, 'DejaVu Sans Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: {badge_color};
    background: {badge_bg};
    border: 1px solid {badge_border};
    padding: 8px 14px;
    border-radius: 6px;
  }}
  .body-row {{
    flex: 1;
    display: grid;
    grid-template-columns: 1fr {sidebar_width_px}px;
    gap: 28px;
    align-items: center;
    min-height: 0;
    padding: 12px 0;
  }}
  .stage {{
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #1a1a1e;
    border: 1px solid #2a2a30;
    border-radius: 12px;
    padding: 12px 16px;
    overflow: hidden;
  }}
  .stage svg {{
    width: 100%;
    height: 100%;
    max-height: 675px;
    display: block;
    overflow: hidden;
  }}
  .sidebar {{
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}
  .panel {{
    background: #1a1a1e;
    border: 1px solid #2a2a30;
    border-radius: 12px;
    padding: 14px 18px;
  }}
  .panel-title {{
    font-size: 12px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #a1a1aa;
    font-weight: 700;
    margin-bottom: 10px;
  }}
  .step {{
    display: flex;
    gap: 11px;
    margin-bottom: 8px;
    align-items: flex-start;
  }}
  .step:last-child {{ margin-bottom: 0; }}
  .step-num {{
    flex: 0 0 22px;
    height: 22px;
    border-radius: 50%;
    background: rgba(232, 184, 90, 0.14);
    border: 1px solid rgba(232, 184, 90, 0.55);
    color: #e8b85a;
    font-size: 12px;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 1px;
  }}
  .step-num.sky {{
    background: rgba(56, 189, 248, 0.14);
    border-color: rgba(56, 189, 248, 0.55);
    color: #38bdf8;
  }}
  .step-num.green {{
    background: rgba(94, 194, 126, 0.14);
    border-color: rgba(94, 194, 126, 0.55);
    color: #5ec27e;
  }}
  .step-text {{
    font-size: 14px;
    line-height: 1.32;
    color: #d4d4d8;
  }}
  .step-text strong {{ color: #fafafa; font-weight: 700; }}
  .step-text code {{
    font-family: ui-monospace, 'DejaVu Sans Mono', monospace;
    font-size: 13px;
    color: #e8b85a;
  }}
  .c-sky {{ color: #38bdf8; font-weight: 700; }}
  .c-gold {{ color: #e8b85a; font-weight: 700; }}
  .c-violet {{ color: #a78bfa; font-weight: 700; }}
  .c-rose {{ color: #fb7185; font-weight: 700; }}
  .c-green {{ color: #5ec27e; font-weight: 700; }}
  .witness-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
  }}
  .stat {{
    background: #141416;
    border: 1px solid #27272a;
    border-radius: 8px;
    padding: 8px 11px;
  }}
  .stat-k {{
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.11em;
    color: #71717a;
    margin-bottom: 3px;
  }}
  .stat-v {{
    font-family: ui-monospace, 'DejaVu Sans Mono', monospace;
    font-size: 16px;
    font-weight: 700;
    color: #fafafa;
  }}
  .stat-v.rose {{ color: #fb7185; }}
  .stat-v.green {{ color: #5ec27e; }}
  .stat-v.gold {{ color: #e8b85a; }}
  .stat-v.sky {{ color: #38bdf8; }}
  .legend {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px 16px;
    font-size: 13px;
    color: #a1a1aa;
  }}
  .lg-item {{ display: flex; align-items: center; gap: 7px; }}
  .swatch {{
    width: 18px;
    height: 3px;
    border-radius: 2px;
    display: inline-block;
  }}
  .swatch.dashed {{
    height: 0;
    border-top: 2px dashed;
    background: transparent !important;
  }}
  .after-wrap {{
    display: flex;
    align-items: center;
    gap: 18px;
  }}
  .mini-grid {{
    width: 112px;
    height: 112px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    border: 2px solid #e4e4e7;
    border-radius: 3px;
    overflow: hidden;
    flex-shrink: 0;
  }}
  .mg-cell {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: ui-monospace, 'DejaVu Sans Mono', monospace;
    font-size: 10px;
    font-weight: 700;
    border: 1px dashed rgba(228, 228, 231, 0.35);
    line-height: 1.25;
  }}
  .mg-cell.filled-tl {{
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.42) 55%, rgba(232, 184, 90, 0.48) 100%);
    color: #fafafa;
  }}
  .mg-cell.filled-br {{
    background: linear-gradient(135deg, rgba(94, 194, 126, 0.46) 45%, rgba(56, 189, 248, 0.42) 100%);
    color: #fafafa;
  }}
  .mg-cell.empty {{
    background: #141416;
    color: #52525b;
  }}
  .after-note {{
    font-size: 14px;
    line-height: 1.38;
    color: #d4d4d8;
  }}
  .after-note strong {{ color: #fafafa; }}
  .after-eq {{
    font-family: ui-monospace, 'DejaVu Sans Mono', monospace;
    font-size: 14px;
    color: #38bdf8;
    font-weight: 700;
    margin-top: 6px;
  }}
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 13px;
    border-top: 1px solid #27272a;
  }}
  .formula {{
    font-family: 'DejaVu Serif', Georgia, serif;
    font-size: 21px;
    color: #fafafa;
    letter-spacing: 0.01em;
  }}
  .formula .eq-accent {{ color: #e8b85a; font-weight: 700; }}
  .formula .eq-rose {{ color: #fb7185; font-weight: 700; }}
  .formula .eq-green {{ color: #5ec27e; font-weight: 700; }}
  .formula .eq-sky {{ color: #38bdf8; font-weight: 700; }}
  .brand {{
    font-size: 14px;
    letter-spacing: 0.12em;
    color: #71717a;
    text-transform: uppercase;
    font-weight: 600;
  }}
  .brand strong {{ color: #e8b85a; }}

{svg_css_overrides}
</style>
</head>
<body>
  <div class="card">
    <div class="header">
      <div>
        <div class="kicker">{kicker}</div>
        <div class="title">{title_html}<span class="subtitle">{subtitle_html}</span></div>
      </div>
      <div class="badge">{badge_html}</div>
    </div>
    <div class="body-row">
      <div class="stage">
        {svg_markup}
      </div>
      <div class="sidebar">
        {sidebar_html}
      </div>
    </div>
    <div class="footer">
      <div class="formula">{footer_formula_html}</div>
      <div class="brand">{footer_brand_html}</div>
    </div>
  </div>
</body>
</html>
"""


def capture_card_png(
    html_path: Path,
    png_path: Path,
    *,
    width: int = CARD_WIDTH,
    height: int = CARD_HEIGHT,
    wait_ms: int = 800,
) -> Path:
    """Rasterize a proof card HTML document to exact ``width x height`` PNG.

    Uses ``photon_platform.studio.capture.capture_html_viewport`` directly when
    importable, otherwise delegates cleanly to the Studio venv Python.

    Args:
        html_path: Source HTML file path.
        png_path: Destination PNG path.
        width: Output pixel width.
        height: Output pixel height.
        wait_ms: Chromium settle delay in milliseconds.

    Returns:
        Resolved path to the generated PNG file.

    Raises:
        RuntimeError: If neither local import nor Studio venv capture succeeds.
    """
    png_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        from photon_platform.studio.capture import capture_html_viewport

        capture_html_viewport(html_path, png_path, width=width, height=height, wait_ms=wait_ms)
        return png_path.resolve()
    except ImportError:
        pass

    if not _STUDIO_PYTHON.is_file():
        msg = f"Studio Python not found at {_STUDIO_PYTHON}; cannot rasterize proof card."
        raise RuntimeError(msg)

    snippet = (
        "from pathlib import Path; "
        "from photon_platform.studio.capture import capture_html_viewport; "
        f"capture_html_viewport(Path({str(html_path)!r}), Path({str(png_path)!r}), "
        f"width={width}, height={height}, wait_ms={wait_ms})"
    )
    subprocess.run([str(_STUDIO_PYTHON), "-c", snippet], check=True)
    return png_path.resolve()
