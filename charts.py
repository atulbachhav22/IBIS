"""SVG and CSS chart generators for the IBISWorld report."""

import math

from utils import esc, fmt_num
from constants import CHART_COLORS


def svg_donut(segments: list, colors: list, size: int = 220) -> str:
    """Generate an SVG donut chart with a colour-coded legend."""
    cx = cy = size / 2
    r_outer = size * 0.40
    r_inner = r_outer * 0.58

    paths = []
    angle = -90.0  # start at 12 o'clock

    valid = [(s, c) for s, c in zip(segments, colors) if float(s.get("Percentage") or 0) > 0]
    if not valid:
        return '<div class="ph-chart" style="height:220px;"><span>No chart data</span></div>'

    for seg, color in valid:
        pct = float(seg.get("Percentage") or 0)
        sweep = pct * 3.6
        end_angle = angle + sweep

        sa = math.radians(angle)
        ea = math.radians(end_angle)

        x1 = cx + r_outer * math.cos(sa); y1 = cy + r_outer * math.sin(sa)
        x2 = cx + r_outer * math.cos(ea); y2 = cy + r_outer * math.sin(ea)
        ix1 = cx + r_inner * math.cos(ea); iy1 = cy + r_inner * math.sin(ea)
        ix2 = cx + r_inner * math.cos(sa); iy2 = cy + r_inner * math.sin(sa)

        large = 1 if sweep > 180 else 0
        d = (f"M {x1:.2f},{y1:.2f} "
             f"A {r_outer:.2f},{r_outer:.2f} 0 {large},1 {x2:.2f},{y2:.2f} "
             f"L {ix1:.2f},{iy1:.2f} "
             f"A {r_inner:.2f},{r_inner:.2f} 0 {large},0 {ix2:.2f},{iy2:.2f} Z")

        label = esc(seg.get("SegmentName") or "")
        paths.append(
            f'<path d="{d}" fill="{color}" stroke="white" stroke-width="2">'
            f'<title>{label}: {pct:.1f}%</title></path>'
        )
        angle = end_angle

    svg = (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
        f'xmlns="http://www.w3.org/2000/svg">{"".join(paths)}</svg>'
    )

    legend_rows = []
    for seg, color in zip(segments, colors):
        pct = float(seg.get("Percentage") or 0)
        name = esc(seg.get("SegmentName") or "")
        rev = seg.get("Revenue")
        unit = seg.get("Unit", "$m")
        rev_str = (
            f" &nbsp;<span style='color:#8A9BB0;font-size:11px;'>({fmt_num(rev, unit)})</span>"
            if rev else ""
        )
        legend_rows.append(
            f'<div class="legend-item">'
            f'<div class="legend-dot" style="background:{color};"></div>'
            f'<span>{name}{rev_str}</span>'
            f'<span class="legend-pct">{pct:.1f}%</span>'
            f'</div>'
        )

    return (
        f'<div class="donut-wrap">'
        f'<div style="flex-shrink:0;">{svg}</div>'
        f'<div class="donut-legend">{"".join(legend_rows)}</div>'
        f'</div>'
    )


def svg_line_chart(year_data: list, width: int = 520, height: int = 170,
                   color: str = "#003366", current_year: int = None) -> str:
    """Generate an SVG line/area chart for time-series data."""
    if not year_data:
        return '<div class="ph-chart" style="height:170px;"><span>No data</span></div>'

    values = [float(d.get("CurrentValue") or 0) for d in year_data]
    years = [d.get("Year", "") for d in year_data]
    n = len(values)
    if n < 2:
        return ""

    pad_l, pad_r, pad_t, pad_b = 10, 10, 16, 28
    cw = width - pad_l - pad_r
    ch = height - pad_t - pad_b

    vmin = min(values) * 0.85
    vmax = max(values) * 1.08
    if vmax == vmin:
        vmax = vmin + 1

    def px(i):
        return pad_l + i * cw / (n - 1)

    def py(v):
        return pad_t + ch - (v - vmin) / (vmax - vmin) * ch

    points = [(px(i), py(v)) for i, v in enumerate(values)]
    polyline_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)

    area_pts = (
        f"{px(0):.1f},{pad_t + ch:.1f} "
        + polyline_pts
        + f" {px(n - 1):.1f},{pad_t + ch:.1f}"
    )

    split_x = None
    if current_year:
        for i, d in enumerate(year_data):
            if d.get("Year") == current_year:
                split_x = px(i)
                break

    step = max(1, n // 8)
    labels = [
        f'<text x="{px(i):.1f}" y="{height - 4}" text-anchor="middle" '
        f'font-size="9" fill="#8A9BB0">{years[i]}</text>'
        for i in range(0, n, step)
    ]

    grad_id = f"grad_{abs(hash(str(year_data[:2]))) % 9999}"

    divider = ""
    if split_x:
        divider = (
            f'<line x1="{split_x:.1f}" y1="{pad_t}" x2="{split_x:.1f}" '
            f'y2="{pad_t + ch}" stroke="#CBD5E1" stroke-dasharray="4,3" stroke-width="1.2"/>'
            f'<text x="{split_x + 3:.1f}" y="{pad_t + 10}" font-size="8.5" fill="#94A3B8">Forecast</text>'
        )

    return f"""<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="{color}" stop-opacity="0.03"/>
    </linearGradient>
  </defs>
  <polygon points="{area_pts}" fill="url(#{grad_id})"/>
  {divider}
  <polyline points="{polyline_pts}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>
  {''.join(labels)}
</svg>"""


def svg_hbar(items: list, max_pct: float = None, bar_color: str = "#003366") -> str:
    """Render a horizontal bar chart using CSS (no SVG required)."""
    if not items:
        return ""
    if max_pct is None:
        max_pct = max(float(it.get("Percentage") or 0) for it in items) or 1

    COLOR_MAP = {
        "Profit": "#F7901E", "Purchases": "#1B4F82",
        "Other Costs": "#0097A7", "Wages": "#27AE60",
        "Rent": "#2A7ACD", "Utilities": "#8E44AD",
        "Depreciation": "#607D8B", "Marketing": "#E67E22",
    }

    rows = []
    for it in items:
        label = it.get("Cost", "")
        pct = (
            float(it.get("Years", [{}])[0].get("Percentage") or 0)
            if "Years" in it else float(it.get("Percentage") or 0)
        )
        bar_w = min(100, (pct / max_pct) * 100) if max_pct else 0
        col = COLOR_MAP.get(label, bar_color)
        rows.append(
            f'<div class="cost-row">'
            f'<div class="cost-label">{esc(label)}</div>'
            f'<div class="cost-bar-bg">'
            f'<div class="cost-bar-fill" style="width:{bar_w:.1f}%;background:{col};">{pct:.1f}%</div>'
            f'</div></div>'
        )
    return "".join(rows)
