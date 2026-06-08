"""HTML section renderers for the IBISWorld report generator."""

from datetime import datetime

from constants import CHART_COLORS, TREND_CLASS
from utils import esc, fmt_num, fmt_growth, growth_class, level_badge, img_tag
from charts import svg_donut, svg_line_chart, svg_hbar


# ── Cover ─────────────────────────────────────────────────────────────────────

def render_cover(title, code, author, pub_date, year, definition_html):
    date_str = ""
    if pub_date:
        try:
            dt = datetime.fromisoformat(pub_date.replace("Z", ""))
            date_str = dt.strftime("%B %d, %Y")
        except Exception:
            date_str = pub_date

    return f"""
<div class="cover" id="cover">
  <div class="cover-inner">
    <div class="cover-badge">
      <span class="code-dot"></span>
      Industry Code: <strong>{esc(str(code or ""))}</strong>
    </div>
    <div class="cover-title">{esc(title or "Industry Report")}</div>
    <div class="cover-subtitle">
      <span>Author: <strong>{esc(author or "IBISWorld")}</strong></span>
      <span class="sep">|</span>
      <span>Published: <strong>{esc(date_str)}</strong></span>
      <span class="sep">|</span>
      <span>Year: <strong>{esc(str(year or ""))}</strong></span>
    </div>
    <div class="cover-definition">{definition_html or ""}</div>
  </div>
</div>"""


# ── KPI strip & highlights ────────────────────────────────────────────────────

def render_kpi_strip(highlights: list, year: int) -> str:
    primary_keys = {"Revenue", "Employment", "Establishments", "Profit Margin"}
    primary = [h for h in highlights if h.get("Highlight") in primary_keys]
    if len(primary) < 4:
        primary = highlights[:4]

    cards = []
    accent = True
    for h in primary:
        label = h.get("Highlight", "")
        val_str = fmt_num(h.get("Value"), h.get("Unit", ""))
        hist_str = fmt_growth(h.get("HistoricalGrowth"))
        hist_cls = growth_class(h.get("HistoricalGrowth"))
        fcast_str = fmt_growth(h.get("ForecastGrowth"))
        fcast_cls = growth_class(h.get("ForecastGrowth"))
        accent_cls = " accent" if accent else ""
        accent = False

        growth_html = ""
        if hist_str:
            growth_html += f'<div class="kpi-change {hist_cls}">Hist: {hist_str}</div>'
        if fcast_str:
            growth_html += f'<div class="kpi-change {fcast_cls}">Fcast: {fcast_str}</div>'

        cards.append(f"""
  <div class="kpi-card{accent_cls}">
    <div class="kpi-label">{esc(label)}</div>
    <div class="kpi-value">{esc(val_str)}</div>
    <div class="kpi-unit">{esc(h.get("Unit", ""))}</div>
    {growth_html}
  </div>""")

    return '<div class="kpi-strip">' + "".join(cards) + "</div>"


def render_highlights_grid(highlights: list) -> str:
    skip = {"Revenue", "Employment", "Establishments", "Profit Margin"}
    rows = []
    for h in highlights:
        if h.get("Highlight") in skip:
            continue
        label = h.get("Highlight", "")
        val_str = fmt_num(h.get("Value"), h.get("Unit", ""))
        hist_str = fmt_growth(h.get("HistoricalGrowth"))
        fcast_str = fmt_growth(h.get("ForecastGrowth"))

        growth_items = ""
        if hist_str:
            growth_items += f'<span class="g-item {growth_class(h.get("HistoricalGrowth"))}">Hist {hist_str}</span>'
        if fcast_str:
            growth_items += f'<span class="g-item {growth_class(h.get("ForecastGrowth"))}">Fcast {fcast_str}</span>'

        rows.append(f"""
  <div class="highlight-card">
    <div class="hc-label">{esc(label)}</div>
    <div class="hc-value">{esc(val_str)}</div>
    <div class="hc-unit">{esc(h.get("Unit", ""))}</div>
    <div class="hc-growth">{growth_items}</div>
  </div>""")

    return (
        '<div class="section-head">'
        '<div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white">'
        '<path d="M3 13h4v8H3v-8zm7-6h4v14h-4V7zm7-4h4v18h-4V3z"/></svg></div>'
        '<h2>Key Statistics</h2></div>'
        '<div class="card"><div class="chart-title" style="margin-bottom:14px;">Additional Highlights</div>'
        '<div class="highlights-grid">' + "".join(rows) + "</div></div>"
    )


# ── Industry structure ────────────────────────────────────────────────────────

def render_industry_structure(structure: list) -> str:
    if not structure:
        return ""
    rows = []
    for item in structure:
        char = esc(item.get("Characteristic", ""))
        level = item.get("Level", "")
        trend = item.get("Trend") or ""
        tcls = TREND_CLASS.get(trend, "")
        trend_cell = (
            f'<span class="trend-badge {tcls}">{esc(trend)}</span>'
            if trend else "<span>—</span>"
        )
        rows.append(
            f"<tr><td>{char}</td>"
            f"<td>{level_badge(level)}</td>"
            f"<td>{trend_cell}</td></tr>"
        )

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M4 4h16v2H4V4zm0 4h10v2H4V8zm0 4h13v2H4v-2zm0 4h7v2H4v-2z"/></svg></div>
    <h2>Industry Structure</h2>
  </div>
  <div class="card" style="padding:0;overflow:hidden;">
    <table class="struct-table">
      <thead><tr><th>Characteristic</th><th>Level</th><th>Trend</th></tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table>
  </div>
</div>"""


# ── SWOT ─────────────────────────────────────────────────────────────────────

def render_swot(swot: dict) -> str:
    if not swot:
        return ""

    def list_items(items):
        return "".join(f"<li>{esc(str(it))}</li>" for it in (items or []))

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg></div>
    <h2>SWOT Analysis</h2>
  </div>
  <div class="swot-grid">
    <div class="swot-box swot-s"><div class="swot-head">Strengths</div><ul class="swot-list">{list_items(swot.get("Strengths"))}</ul></div>
    <div class="swot-box swot-w"><div class="swot-head">Weaknesses</div><ul class="swot-list">{list_items(swot.get("Weaknesses"))}</ul></div>
    <div class="swot-box swot-o"><div class="swot-head">Opportunities</div><ul class="swot-list">{list_items(swot.get("Opportunities"))}</ul></div>
    <div class="swot-box swot-t"><div class="swot-head">Threats</div><ul class="swot-list">{list_items(swot.get("Threats"))}</ul></div>
  </div>
</div>"""


# ── Analysis blocks (generic) ────────────────────────────────────────────────

def render_analysis_blocks(items: list, heading: str = "", icon_path: str = "") -> str:
    """Render a list of {Headline, Analysis:[{HTML}]} items."""
    if not items:
        return ""

    blocks = []
    for i, item in enumerate(items):
        headline = item.get("Headline", "")
        body_html = "".join(
            a.get("HTML") or a.get("PlainText") or ""
            for a in item.get("Analysis", [])
        )
        divider = '<div class="divider"></div>' if i < len(items) - 1 else ""
        hl_html = f'<div class="analysis-headline">{esc(headline)}</div>' if headline else ""
        blocks.append(
            f'<div class="analysis-section">{hl_html}'
            f'<div class="analysis-body">{body_html}</div></div>{divider}'
        )

    icon_svg = (
        f'<svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="{icon_path}"/></svg>'
        if icon_path else
        '<svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm-1 7V3.5L18.5 9H13z"/></svg>'
    )
    head_html = (
        f'<div class="section-head"><div class="section-icon">{icon_svg}</div>'
        f'<h2>{esc(heading)}</h2></div>'
    ) if heading else ""

    return (
        f'<div class="section">{head_html}'
        f'<div class="card">{"".join(blocks)}</div></div>'
    )


def render_single_analysis(obj: dict, heading: str = "", image_path: str = None) -> str:
    """Render {Characteristic, Level, Trend, Analysis:[{Headline, Analysis}]}.
    Shows an optional chart image alongside the text when image_path is given.
    """
    if not obj:
        return ""
    level = obj.get("Level", "")
    trend = obj.get("Trend", "")
    analyses = obj.get("Analysis", [])

    level_html = ""
    if level:
        level_html = (
            f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px;">'
            f'{level_badge(level)}'
            + (f'<span class="trend-badge {TREND_CLASS.get(trend, "")}">{esc(trend)}</span>' if trend else "")
            + f'</div>'
        )

    blocks = []
    for i, item in enumerate(analyses):
        headline = item.get("Headline", "")
        body = "".join(a.get("HTML") or a.get("PlainText") or "" for a in item.get("Analysis", []))
        divider = '<div class="divider"></div>' if i < len(analyses) - 1 else ""
        hl = f'<div class="analysis-headline">{esc(headline)}</div>' if headline else ""
        blocks.append(f'<div class="analysis-section">{hl}<div class="analysis-body">{body}</div></div>{divider}')

    icon_svg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M3.5 18.49l6-6.01 4 4L22 6.92l-1.41-1.41-7.09 7.97-4-4L2 16.99z"/></svg>'
    head_html = (
        f'<div class="section-head"><div class="section-icon">{icon_svg}</div>'
        f'<h2>{esc(heading)}</h2></div>'
    ) if heading else ""

    if image_path:
        body_html = (
            f'<div class="chart-row" style="align-items:start;">'
            f'<div>{img_tag(image_path, alt=heading)}</div>'
            f'<div>{level_html}{"".join(blocks)}</div>'
            f'</div>'
        )
    else:
        body_html = f'{level_html}{"".join(blocks)}'

    return f'<div class="section">{head_html}<div class="card">{body_html}</div></div>'


# ── Key External Drivers ──────────────────────────────────────────────────────

def render_key_external_drivers(drivers: list) -> str:
    if not drivers:
        return ""
    cards = []
    for d in drivers:
        name = d.get("Headline") or d.get("Driver", {}).get("Name", "")
        weight = d.get("Weight", "")
        positive = d.get("PositiveEffect", True)
        body = "".join(
            a.get("HTML") or a.get("PlainText") or ""
            for a in d.get("Analysis", [])
        )
        effect_cls = "d-pos" if positive else "d-neg"
        effect_text = "Positive" if positive else "Negative"
        cards.append(
            f'<div class="driver-card">'
            f'<div class="driver-head">'
            f'<span class="d-title">{esc(name)}</span>'
            f'<div class="d-badges">'
            f'<span class="d-weight">Weight: {esc(str(weight))}%</span>'
            f'<span class="d-effect {effect_cls}">{effect_text}</span>'
            f'</div></div>'
            f'<div class="driver-body">{body}</div></div>'
        )

    return f"""
<div class="section" id="sec-KeyExternalDrivers">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M12 2a10 10 0 1 0 0 20A10 10 0 0 0 12 2zm1 17.93V18c0-.55-.45-1-1-1s-1 .45-1 1v1.93C7.06 19.48 4.52 16.94 4.07 14H6c.55 0 1-.45 1-1s-.45-1-1-1H4.07C4.52 8.06 7.06 5.52 10 5.07V7c0 .55.45 1 1 1s1-.45 1-1V5.07C15.94 5.52 18.48 8.06 18.93 11H17c-.55 0-1 .45-1 1s.45 1 1 1h1.93c-.45 2.94-2.99 5.48-5.93 5.93z"/></svg></div>
    <h2>Key External Drivers</h2>
  </div>
  {"".join(cards)}
</div>"""


# ── Products & Services / Major Markets ──────────────────────────────────────

def render_segments_with_analysis(segments: list, analyses: list,
                                  heading: str, section_id: str = "",
                                  caption: str = "", image_path: str = None) -> str:
    if not segments and not analyses:
        return ""

    if image_path:
        chart_html = img_tag(image_path, alt=heading)
        legend_rows = []
        for seg, color in zip(segments, CHART_COLORS[:len(segments)]):
            pct = float(seg.get("Percentage") or 0)
            name = esc(seg.get("SegmentName") or "")
            rev = seg.get("Revenue")
            unit = seg.get("Unit", "$m")
            rev_str = f"&nbsp;<span class='leg-rev'>({fmt_num(rev, unit)})</span>" if rev else ""
            legend_rows.append(
                f'<div class="legend-item">'
                f'<div class="legend-dot" style="background:{color};"></div>'
                f'<span>{name}{rev_str}</span>'
                f'<span class="legend-pct">{pct:.1f}%</span>'
                f'</div>'
            )
        chart_area = (
            f'<div class="img-chart-wrap">{chart_html}'
            f'<div class="donut-legend" style="margin-top:10px;">{"".join(legend_rows)}</div>'
            f'</div>'
        )
    else:
        chart_area = svg_donut(segments, CHART_COLORS[:len(segments)])

    analysis_blocks = []
    for i, item in enumerate(analyses or []):
        headline = item.get("Headline", "")
        body = "".join(a.get("HTML") or "" for a in item.get("Analysis", []))
        divider = '<div class="divider"></div>' if i < len(analyses) - 1 else ""
        hl = f'<div class="analysis-headline">{esc(headline)}</div>' if headline else ""
        analysis_blocks.append(
            f'<div class="analysis-section">{hl}<div class="analysis-body">{body}</div></div>{divider}'
        )

    id_attr = f' id="{section_id}"' if section_id else ""
    caption_html = f'<div class="caption-box">{esc(caption)}</div>' if caption else ""

    return f"""
<div class="section"{id_attr}>
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2z"/></svg></div>
    <h2>{esc(heading)}</h2>
  </div>
  {caption_html}
  <div class="card">
    <div class="chart-row">
      <div class="chart-wrap">
        <div class="chart-title">Segmentation</div>
        {chart_area}
      </div>
      <div class="chart-wrap">{"".join(analysis_blocks)}</div>
    </div>
  </div>
</div>"""


# ── Cost Structure ────────────────────────────────────────────────────────────

def render_cost_structure(costs: list, analyses: list = None, image_path: str = None) -> str:
    if not costs:
        return ""

    max_pct = max(
        float(c.get("Years", [{}])[0].get("Percentage") or 0) for c in costs
    ) if costs else 100
    bars = svg_hbar(costs, max_pct=max_pct)

    analysis_html = ""
    if analyses:
        for item in analyses:
            headline = item.get("Headline", "")
            body = "".join(a.get("HTML") or "" for a in item.get("Analysis", []))
            hl = f'<div class="analysis-headline">{esc(headline)}</div>' if headline else ""
            analysis_html += f'<div class="analysis-section">{hl}<div class="analysis-body">{body}</div></div>'

    if image_path:
        left_col = f'<div class="chart-title" style="margin-bottom:10px;">Cost Breakdown</div>{img_tag(image_path, alt="Cost Structure")}'
        right_col = f'<div class="chart-title" style="margin-bottom:14px;">Detail</div>{bars}{analysis_html}'
    else:
        left_col = f'<div class="chart-title" style="margin-bottom:14px;">Operating Cost Breakdown</div>{bars}'
        right_col = analysis_html

    return f"""
<div class="section" id="sec-CostStructure">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M11.8 10.9c-2.27-.59-3-1.2-3-2.15 0-1.09 1.01-1.85 2.7-1.85 1.78 0 2.44.85 2.5 2.1h2.21c-.07-1.72-1.12-3.3-3.21-3.81V3h-3v2.16c-1.94.42-3.5 1.68-3.5 3.61 0 2.31 1.91 3.46 4.7 4.13 2.5.6 3 1.48 3 2.41 0 .69-.49 1.79-2.7 1.79-2.06 0-2.87-.92-2.98-2.1h-2.2c.12 2.19 1.76 3.42 3.68 3.83V21h3v-2.15c1.95-.37 3.5-1.5 3.5-3.55 0-2.84-2.43-3.81-4.7-4.4z"/></svg></div>
    <h2>Cost Structure</h2>
  </div>
  <div class="card">
    <div class="chart-row">
      <div>{left_col}</div>
      <div>{right_col}</div>
    </div>
  </div>
</div>"""


# ── Key Statistics ────────────────────────────────────────────────────────────

def render_key_statistics(stats: list, current_year: int, image_map: dict = None) -> str:
    if not stats:
        return ""
    image_map = image_map or {}

    img_cards = []
    for key, label in [("revenue", "Revenue"), ("employees", "Employees"),
                        ("businesses", "Businesses"), ("profitmargin", "Profit Margin")]:
        path = image_map.get(key)
        if path:
            img_cards.append(
                f'<div class="stat-img-card">'
                f'<div class="chart-title">{esc(label)}</div>'
                f'{img_tag(path, alt=label)}</div>'
            )

    img_grid_html = ""
    if img_cards:
        img_grid_html = (
            f'<div class="card stat-img-grid" style="margin-bottom:14px;">'
            f'<div class="chart-title" style="margin-bottom:14px;">Key Trend Charts</div>'
            f'<div class="stat-imgs-row">{"".join(img_cards)}</div>'
            f'<div class="footnote">Source: IBISWorld. Charts include historical and forecast data.</div>'
            f'</div>'
        )

    svg_chart_html = ""
    if not img_cards:
        rev_stat = next((s for s in stats if s.get("Caption") == "Revenue"), stats[0] if stats else None)
        if rev_stat:
            svg_chart_html = (
                '<div class="card" style="margin-bottom:14px;">'
                '<div class="chart-title">Revenue Trend</div>'
                + svg_line_chart(rev_stat.get("Years", []), current_year=current_year)
                + '<div class="footnote">Note: Shaded area = historical. Dashed line marks forecast period.</div>'
                + '</div>'
            )

    all_years = sorted({d["Year"] for s in stats for d in s.get("Years", [])})
    cur_idx = all_years.index(current_year) if current_year in all_years else len(all_years) - 1
    show_years = all_years[max(0, cur_idx - 5): cur_idx + 6]

    header_cells = "".join(
        f'<th class="{"yr-cur" if y == current_year else ("yr-fct" if y > current_year else "")}">'
        f'{y}{"E" if y == current_year else ("F" if y > current_year else "")}</th>'
        for y in show_years
    )

    rows = []
    for stat in stats:
        caption = stat.get("Caption", "")
        unit = stat.get("Unit", "")
        year_map = {d["Year"]: d.get("CurrentValue") for d in stat.get("Years", [])}
        cells = ""
        for y in show_years:
            v = year_map.get(y)
            val_str = fmt_num(v, unit) if v is not None else "—"
            cls = "yr-cur" if y == current_year else ("yr-fct" if y > current_year else "")
            cells += f'<td class="{cls}">{val_str}</td>'
        rows.append(f"<tr><td>{esc(caption)} ({esc(unit)})</td>{cells}</tr>")

    return f"""
<div class="section" id="sec-KeyStatistics">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M3 13h4v8H3v-8zm7-6h4v14h-4V7zm7-4h4v18h-4V3z"/></svg></div>
    <h2>Key Statistics</h2>
  </div>
  {img_grid_html}{svg_chart_html}
  <div class="card" style="padding:0;overflow:hidden;">
    <div style="overflow-x:auto;">
      <table class="stats-table">
        <thead><tr><th>Metric</th>{header_cells}</tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
    </div>
    <div class="footnote" style="padding:10px 16px;">E = Estimate (current year); F = Forecast</div>
  </div>
</div>"""


# ── Business Locations ────────────────────────────────────────────────────────

def render_business_locations(locations: list, analysis: list = None) -> str:
    if not locations:
        return ""

    sorted_locs = sorted(locations, key=lambda x: float(x.get("Percentage") or 0), reverse=True)[:10]
    max_pct = float(sorted_locs[0].get("Percentage") or 1) if sorted_locs else 1

    rows = []
    for loc in sorted_locs:
        name = esc(loc.get("Region", loc.get("DisplayName", "")))
        region = esc(loc.get("ParentRegion", ""))
        pct = float(loc.get("Percentage") or 0)
        bar_w = (pct / max_pct) * 100
        rows.append(
            f'<div class="loc-row">'
            f'<div class="loc-name">{name}<br/><span class="loc-region">{region}</span></div>'
            f'<div class="loc-bar-bg"><div class="loc-bar-fill" style="width:{bar_w:.1f}%;">{pct:.1f}%</div></div>'
            f'</div>'
        )

    anal_html = ""
    if analysis:
        blocks = []
        for i, item in enumerate(analysis):
            headline = item.get("Headline", "")
            sub = item.get("Analysis", [])
            body = "".join(a.get("HTML") or a.get("PlainText") or "" for a in sub)
            divider = '<div class="divider"></div>' if i < len(analysis) - 1 else ""
            hl = f'<div class="analysis-headline">{esc(headline)}</div>' if headline else ""
            blocks.append(f'<div class="analysis-section">{hl}<div class="analysis-body">{body}</div></div>{divider}')
        anal_html = f'<div class="card" style="margin-top:10px;">{"".join(blocks)}</div>'

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg></div>
    <h2>Business Locations</h2>
  </div>
  <div class="card">
    <div class="chart-title" style="margin-bottom:16px;">Volume of Output by State (Top 10)</div>
    {"".join(rows)}
    <div class="footnote" style="margin-top:10px;">Sorted by volume of output. Current year estimate.</div>
  </div>
  {anal_html}
</div>"""


# ── Activities ────────────────────────────────────────────────────────────────

def render_activities(activities: list) -> str:
    if not activities:
        return ""
    tags = "".join(
        f'<span style="display:inline-block;background:#eef2f7;border:1px solid #d0d9e8;'
        f'border-radius:4px;padding:5px 12px;margin:4px;font-size:13px;color:#003366;">'
        f'{esc(str(a))}</span>'
        for a in activities
    )
    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M9 11H7v2h2v-2zm4 0h-2v2h2v-2zm4 0h-2v2h2v-2zm2-7h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V9h14v11z"/></svg></div>
    <h2>Key Activities</h2>
  </div>
  <div class="card"><div style="line-height:2;">{tags}</div></div>
</div>"""


# ── Key Ratios ────────────────────────────────────────────────────────────────

def render_key_ratios(ratios: list) -> str:
    if not ratios:
        return ""

    all_years = set()
    for r in ratios:
        for y in (r.get("Years") or []):
            all_years.add(y["Year"])
    years = sorted(all_years)[-10:]

    def fmt_val(v, mult):
        if v is None:
            return "—"
        v = v * mult
        if abs(v) >= 1_000_000:
            return f"${v/1_000_000:.1f}m"
        if abs(v) >= 1_000:
            return f"${v/1_000:.1f}k"
        return f"{v:,.1f}"

    header_cells = "".join(f"<th>{y}</th>" for y in years)
    rows = []
    for r in ratios:
        caption = esc(r.get("Caption", ""))
        unit = r.get("Unit", "")
        mult = r.get("Multiplicator", 1) or 1
        year_map = {y["Year"]: y.get("CurrentValue") for y in (r.get("Years") or [])}
        cells = ""
        for y in years:
            raw = year_map.get(y)
            if raw is None:
                cells += "<td>—</td>"
            elif unit == "$":
                cells += f"<td>{fmt_val(raw, mult)}</td>"
            elif unit == "%":
                cells += f"<td>{raw:.1f}%</td>"
            else:
                cells += f"<td>{raw:,.1f}</td>"
        rows.append(f"<tr><td><strong>{caption}</strong></td>{cells}</tr>")

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M3 13h4v8H3v-8zm7-6h4v14h-4V7zm7-4h4v18h-4V3z"/></svg></div>
    <h2>Key Ratios</h2>
  </div>
  <div class="card" style="padding:0;overflow:hidden;">
    <div style="overflow-x:auto;">
      <table class="stats-table">
        <thead><tr><th>Metric</th>{header_cells}</tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
    </div>
  </div>
</div>"""


# ── Financial Ratios ──────────────────────────────────────────────────────────

def render_financial_ratios(fin_ratios: list) -> str:
    if not fin_ratios:
        return ""

    sections_html = []
    for group in fin_ratios:
        group_name = esc(group.get("GroupName", ""))
        all_size = next(
            (s for s in group.get("AssetSizes", []) if s.get("Size", "").lower() == "all asset sizes"),
            None
        )
        if not all_size:
            continue
        ratios = all_size.get("Ratios", [])
        if not ratios:
            continue

        all_years = set()
        for r in ratios:
            for dp in r.get("DataPoints", []):
                all_years.add(dp["Year"])
        years = sorted(all_years)[-5:]

        header_cells = "".join(f"<th>{y}</th>" for y in years)
        rows = []
        for r in ratios:
            name = esc(r.get("Name", ""))
            dp_map = {dp["Year"]: dp.get("Value") for dp in r.get("DataPoints", [])}
            cells = "".join(
                f"<td>{dp_map[y]:.2f}</td>" if dp_map.get(y) is not None else "<td>—</td>"
                for y in years
            )
            rows.append(f"<tr><td>{name}</td>{cells}</tr>")

        sections_html.append(
            f'<div style="margin-bottom:20px;">'
            f'<div class="chart-title" style="margin-bottom:8px;">{group_name} (All Asset Sizes)</div>'
            f'<div style="overflow-x:auto;">'
            f'<table class="stats-table"><thead><tr><th>Ratio</th>{header_cells}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></div>'
        )

    if not sections_html:
        return ""

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 14H7v-2h5v2zm5-4H7v-2h10v2zm0-4H7V7h10v2z"/></svg></div>
    <h2>Financial Ratios</h2>
  </div>
  <div class="card">
    {"".join(sections_html)}
    <div class="footnote">Source: IBISWorld. Showing "All Asset Sizes" segment. Most recent 5 years.</div>
  </div>
</div>"""


# ── Key Takeaways ─────────────────────────────────────────────────────────────

def render_key_takeaways(takeaways: list) -> str:
    if not takeaways:
        return ""
    chapters = []
    for ch in takeaways:
        chapter_name = ch.get("Chapter", "")
        items = ch.get("Takeaways", [])
        item_html = "".join(
            f'<div class="takeaway-item">{it.get("HTML") or esc(it.get("PlainText") or "")}</div>'
            for it in items
        )
        chapters.append(
            f'<div class="takeaways-chapter">'
            f'<div class="takeaways-chapter-head">{esc(chapter_name)}</div>'
            f'{item_html}</div>'
        )
    return "".join(chapters)


# ── Supply Chain ─────────────────────────────────────────────────────────────

def render_supply_chain(supply_chain: dict, image_path: str = None) -> str:
    if not supply_chain:
        return ""

    def render_sc_items(items, extra_cls=""):
        return "".join(
            f'<div class="sc-item{extra_cls}">{esc(it.get("ShortTitle") or it.get("Title") or "")}</div>'
            for it in (items or [])
        )

    buyers = supply_chain.get("Buyers", {})
    suppliers = supply_chain.get("Suppliers", {})

    text_diagram = f"""
    <div class="supply-chain">
      <div class="sc-column">
        <div class="sc-column-head">Suppliers (Tier 1)</div>
        {render_sc_items(suppliers.get("Tier1", []))}
        <div class="sc-column-head" style="margin-top:12px;">Suppliers (Tier 2)</div>
        {render_sc_items(suppliers.get("Tier2", []), " sc-tier2")}
      </div>
      <div class="sc-column sc-industry-col" style="flex:0.55;text-align:center;">
        <div class="sc-column-head">This Industry</div>
        <div class="sc-item" style="text-align:center;margin:20px auto;font-weight:700;">This Industry</div>
      </div>
      <div class="sc-column">
        <div class="sc-column-head">Buyers (Tier 1)</div>
        {render_sc_items(buyers.get("Tier1", []))}
        <div class="sc-column-head" style="margin-top:12px;">Buyers (Tier 2)</div>
        {render_sc_items(buyers.get("Tier2", []), " sc-tier2")}
      </div>
    </div>"""

    img_html = ""
    if image_path:
        img_html = (
            f'<div style="margin-bottom:16px;">'
            f'{img_tag(image_path, alt="Supply Chain Diagram", caption="IBISWorld Supply Chain")}'
            f'</div><div class="divider"></div>'
        )

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M17 8C8 10 5.9 16.17 3.82 21H5.71c.51-1.2 1.06-2.38 1.7-3.44C9.56 14 14.5 12 22 12v-2l-5-2z"/></svg></div>
    <h2>Supply Chain</h2>
  </div>
  <div class="card" style="padding:16px;">
    {img_html}
    {text_diagram}
  </div>
</div>"""


# ── Key Success Factors ───────────────────────────────────────────────────────

def render_key_success_factors(factors: list) -> str:
    if not factors:
        return ""

    chapters: dict = {}
    for f in factors:
        ch = f.get("Chapter", "General")
        chapters.setdefault(ch, []).append(f)

    chapter_html = []
    for ch_name, items in chapters.items():
        item_html = ""
        for it in items:
            headline = esc(it.get("Headline", ""))
            body = it.get("Analysis", {}).get("HTML") or esc(it.get("Analysis", {}).get("PlainText", ""))
            item_html += (
                f'<div class="ksf-item">'
                f'<div class="ksf-title">{headline}</div>'
                f'<div class="ksf-body">{body}</div>'
                f'</div>'
            )
        chapter_html.append(
            f'<div class="ksf-chapter">'
            f'<div class="ksf-chapter-head">{esc(ch_name)}</div>'
            f'{item_html}</div>'
        )

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/></svg></div>
    <h2>Key Success Factors</h2>
  </div>
  <div class="card">{"".join(chapter_html)}</div>
</div>"""


# ── International Trade ───────────────────────────────────────────────────────

def render_trade_section(trade_data: list, imports_img: str = None,
                         exports_img: str = None) -> str:
    if not imports_img and not exports_img and not trade_data:
        return ""

    def top_countries(ttype, n=6):
        block = next((t for t in trade_data if t.get("Type") == ttype), None)
        if not block:
            return []
        years = block.get("Years", [])
        if not years:
            return []
        latest = sorted(years, key=lambda y: y.get("Year", 0))[-1]
        valid = [d for d in latest.get("Data", []) if float(d.get("Percentage") or 0) > 0]
        return sorted(valid, key=lambda d: float(d.get("Percentage") or 0), reverse=True)[:n]

    def country_rows(countries):
        if not countries:
            return "<p style='color:#5A6A80;font-size:12px;'>No data available.</p>"
        max_pct = float(countries[0].get("Percentage") or 1)
        rows = []
        for c in countries:
            name = esc(c.get("Country", ""))
            pct = float(c.get("Percentage") or 0)
            bar_w = (pct / max_pct) * 100
            rows.append(
                f'<div class="loc-row">'
                f'<div class="loc-name" style="width:100px;">{name}</div>'
                f'<div class="loc-bar-bg"><div class="loc-bar-fill" style="width:{bar_w:.1f}%;background:#003366;">{pct:.1f}%</div></div>'
                f'</div>'
            )
        return "".join(rows)

    exports_col = ""
    if exports_img:
        top_exp = top_countries("Exports")
        exports_col = (
            f'<div class="trade-col">'
            f'<div class="chart-title" style="margin-bottom:10px;">Exports by Destination</div>'
            f'{img_tag(exports_img, alt="Export Destinations")}'
            f'<div style="margin-top:12px;">{country_rows(top_exp)}</div>'
            f'</div>'
        )

    imports_col = ""
    if imports_img:
        top_imp = top_countries("Imports")
        imports_col = (
            f'<div class="trade-col">'
            f'<div class="chart-title" style="margin-bottom:10px;">Imports by Source</div>'
            f'{img_tag(imports_img, alt="Import Sources")}'
            f'<div style="margin-top:12px;">{country_rows(top_imp)}</div>'
            f'</div>'
        )

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93V18c0-.55-.45-1-1-1s-1 .45-1 1v1.93C7.06 19.48 4.52 16.94 4.07 14H6c.55 0 1-.45 1-1s-.45-1-1-1H4.07C4.52 8.06 7.06 5.52 10 5.07V7c0 .55.45 1 1 1s1-.45 1-1V5.07C15.94 5.52 18.48 8.06 18.93 11H17c-.55 0-1 .45-1 1s.45 1 1 1h1.93c-.45 2.94-2.99 5.48-5.93 5.93z"/></svg></div>
    <h2>International Trade</h2>
  </div>
  <div class="card">
    <div class="trade-grid">
      {exports_col}
      {imports_col}
    </div>
  </div>
</div>"""


# ── Related Industries ────────────────────────────────────────────────────────

def render_related_industries(related: list) -> str:
    if not related:
        return ""

    def render_group(group_name, items):
        if not items:
            return ""
        cards = ""
        for it in items:
            code = esc(it.get("Code", ""))
            title = esc(it.get("Title", ""))
            date = it.get("PublishedDate", "")
            country = esc(it.get("Country", ""))
            try:
                date_str = datetime.fromisoformat(date.replace("Z", "")).strftime("%b %Y")
            except Exception:
                date_str = date[:7] if date else ""
            cards += (
                f'<div class="related-item">'
                f'<div class="ri-code">{country} – {code}</div>'
                f'<div class="ri-title">{title}</div>'
                f'<div class="ri-date">Updated {date_str}</div>'
                f'</div>'
            )
        return (
            f'<div class="related-section-head">{esc(group_name)}</div>'
            f'<div class="related-grid">{cards}</div>'
        )

    competitors = []
    complementors = []
    intl = []
    for r in related:
        if isinstance(r, dict):
            if "Competitors" in r:
                competitors = r["Competitors"]
            if "Complementors" in r:
                complementors = r["Complementors"]
            if "RelatedInternationalIndustries" in r:
                intl = r["RelatedInternationalIndustries"]

    return f"""
<div class="section">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg></div>
    <h2>Related Industries</h2>
  </div>
  <div class="card">
    {render_group("Competitors", competitors)}
    {render_group("Complementors", complementors)}
    {render_group("International", intl)}
  </div>
</div>"""
