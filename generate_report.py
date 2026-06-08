#!/usr/bin/env python3
"""
IBIS Industry Report Generator
Reads a JSON response file and generates a formatted, self-contained HTML report.

Usage:
    python generate_report.py <input.json> [output.html]

If output is omitted, writes to <input_basename>_report.html
"""

import json
import sys
import os
from datetime import datetime

from constants import SECTION_IDS
from styles import build_css
from utils import esc, with_id, get_section, build_image_map
from renderers import (
    render_cover,
    render_kpi_strip,
    render_highlights_grid,
    render_key_takeaways,
    render_industry_structure,
    render_swot,
    render_key_external_drivers,
    render_analysis_blocks,
    render_single_analysis,
    render_segments_with_analysis,
    render_cost_structure,
    render_key_statistics,
    render_business_locations,
    render_activities,
    render_key_ratios,
    render_financial_ratios,
    render_trade_section,
    render_supply_chain,
    render_key_success_factors,
    render_related_industries,
)


# ─────────────────────────────────────────────────────────────────────────────
# Main assembler
# ─────────────────────────────────────────────────────────────────────────────
def generate(data: dict) -> str:
    sections = data.get("Sections", [])

    title          = get_section(sections, "Title") or "Industry Report"
    code           = get_section(sections, "Code") or ""
    author         = get_section(sections, "Author") or ""
    pub_date       = get_section(sections, "PublicationDate") or ""
    year           = get_section(sections, "Year") or datetime.now().year
    definition     = get_section(sections, "Definition") or {}
    highlights     = get_section(sections, "Highlights") or []
    related        = get_section(sections, "RelatedIndustries") or []
    caption_obj    = get_section(sections, "Caption") or {}
    products_segs  = get_section(sections, "ProductsAndServicesSegments") or []
    products_anal  = get_section(sections, "ProductsAndServicesAnalysis") or []
    structure      = get_section(sections, "IndustryStructure") or []
    swot           = get_section(sections, "SWOT") or {}
    drivers        = get_section(sections, "KeyExternalDrivers") or []
    exec_sum       = get_section(sections, "ExecutiveSummaryAnalysis") or {}
    cur_perf       = get_section(sections, "CurrentPerformanceAnalysis") or []
    volatility     = get_section(sections, "Volatility") or {}
    ksf            = get_section(sections, "KeySuccessFactors") or []
    outlook        = get_section(sections, "OutlookAnalysis") or []
    lifecycle      = get_section(sections, "LifeCycle") or {}
    markets_segs   = get_section(sections, "MajorMarketSegments") or []
    markets_anal   = get_section(sections, "MajorMarketsAnalysis") or []
    trade_data     = get_section(sections, "TradeData") or []
    innovation     = get_section(sections, "Innovation") or {}
    biz_locs       = get_section(sections, "BusinessLocations") or []
    biz_locs_anal  = get_section(sections, "BusinessLocationsAnalysis") or []
    conc           = get_section(sections, "Concentration") or {}
    barriers       = get_section(sections, "BarriersToEntry") or {}
    competition    = get_section(sections, "Competition") or {}
    substitutes    = get_section(sections, "Substitutes") or {}
    supply_chain   = get_section(sections, "SupplyChain") or {}
    buyer_power    = get_section(sections, "BuyerPower") or {}
    supplier_power = get_section(sections, "SupplierPower") or {}
    regulation     = get_section(sections, "Regulation") or {}
    assistance     = get_section(sections, "Assistance") or {}
    cost_struct    = get_section(sections, "CostStructure") or []
    cost_anal      = get_section(sections, "CostStructureAnalysis") or []
    key_stats      = get_section(sections, "KeyStatistics") or []
    key_ratios     = get_section(sections, "KeyRatios") or []
    fin_ratios     = get_section(sections, "FinancialRatios") or []
    tech           = get_section(sections, "TechnologyAndSystems") or {}
    activities     = get_section(sections, "Activities") or []
    takeaways      = get_section(sections, "KeyTakeaways") or []

    def_html   = definition.get("HTML") or definition.get("PlainText") or ""
    caption    = caption_obj.get("PlainText") or ""
    exec_html  = exec_sum.get("HTML") or exec_sum.get("PlainText") or ""

    img = build_image_map(sections)

    nav_html = """
<nav class="top-bar">
  <div class="top-bar-brand">IBIS<span>World</span></div>
  <div class="top-bar-nav">
    <a href="#sec-ExecutiveSummary">Performance</a>
    <a href="#sec-ProductsAndServices">Products &amp; Markets</a>
    <a href="#sec-KeyExternalDrivers">Operations</a>
    <a href="#sec-CostStructure">Industry Data</a>
    <a href="#sec-OutlookAnalysis">Outlook</a>
  </div>
</nav>"""

    kpi_html = render_kpi_strip(highlights, year) if highlights else ""
    hl_grid  = render_highlights_grid(highlights) if highlights else ""

    takeaways_html = render_key_takeaways(takeaways)
    exec_section = f"""
<div class="section" id="sec-ExecutiveSummary">
  <div class="section-head">
    <div class="section-icon"><svg width="14" height="14" viewBox="0 0 24 24" fill="white"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm-1 7V3.5L18.5 9H13z"/></svg></div>
    <h2>Executive Summary</h2>
  </div>
  <div class="two-col">
    <div class="card">
      <div class="chart-title" style="margin-bottom:14px;">Industry Overview</div>
      <div class="analysis-body">{exec_html}</div>
    </div>
    <div class="card">
      <div class="chart-title" style="margin-bottom:14px;">Key Takeaways</div>
      {takeaways_html}
    </div>
  </div>
</div>"""

    stats_section = ""
    if highlights:
        stats_section = (
            f'<div class="section" id="sec-Highlights">{kpi_html}{hl_grid}</div>'
        )

    struct_html  = with_id(render_industry_structure(structure), "sec-IndustryStructure")
    swot_html    = with_id(render_swot(swot), "sec-SWOT")
    drivers_html = render_key_external_drivers(drivers)

    perf_html = with_id(render_analysis_blocks(
        cur_perf, "Current Performance",
        "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67V7z"
    ), "sec-CurrentPerformance")

    prods_html = render_segments_with_analysis(
        products_segs, products_anal,
        "Products & Services", "sec-ProductsAndServices", caption,
        image_path=img.get("productsandservices")
    )

    markets_html = render_segments_with_analysis(
        markets_segs, markets_anal, "Major Markets",
        section_id="sec-MajorMarkets",
        image_path=img.get("majormarkets")
    )

    vol_html      = with_id(render_single_analysis(volatility, "Revenue Volatility"), "sec-Volatility")
    lc_html       = with_id(render_single_analysis(lifecycle, "Life Cycle", image_path=img.get("lifecycle")), "sec-LifeCycle")
    barriers_html = with_id(render_single_analysis(barriers, "Barriers to Entry"), "sec-BarriersToEntry")
    comp_html     = with_id(render_single_analysis(competition, "Competition"), "sec-Competition")
    conc_html     = with_id(render_single_analysis(conc, "Market Concentration", image_path=img.get("marketshareconcentration")), "sec-Concentration")
    subs_html     = with_id(render_single_analysis(substitutes, "Availability of Substitutes"), "sec-Substitutes")
    reg_html      = with_id(render_single_analysis(regulation, "Regulation"), "sec-Regulation")
    asst_html     = with_id(render_single_analysis(assistance, "Industry Assistance"), "sec-Assistance")
    innov_html    = with_id(render_single_analysis(innovation, "Technology & Innovation"), "sec-Innovation")
    tech_html     = with_id(render_single_analysis(tech, "Technology & Systems"), "sec-TechnologyAndSystems")
    act_html      = with_id(render_activities(activities), "sec-Activities")

    cost_html = with_id(render_cost_structure(cost_struct, cost_anal, image_path=img.get("coststructure")), "sec-CostStructure")
    ks_html   = with_id(render_key_statistics(key_stats, int(year), image_map=img), "sec-KeyStatistics") if key_stats else ""
    kr_html   = with_id(render_key_ratios(key_ratios), "sec-KeyRatios")
    fr_html   = with_id(render_financial_ratios(fin_ratios), "sec-FinancialRatios")

    locs_html = with_id(render_business_locations(biz_locs, analysis=biz_locs_anal), "sec-BusinessLocations")

    buyer_html = with_id(render_single_analysis(buyer_power, "Buyer Power"), "sec-BuyerPower")
    sup_html   = with_id(render_single_analysis(supplier_power, "Supplier Power"), "sec-SupplierPower")

    trade_html = with_id(render_trade_section(
        trade_data,
        exports_img=img.get("internationaltradeexports"),
        imports_img=img.get("internationaltradeimports")
    ), "sec-TradeData")

    outlook_html = with_id(render_analysis_blocks(
        outlook, "Industry Outlook (Forecast Period)",
        "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2z"
    ), "sec-OutlookAnalysis")

    sc_html  = with_id(render_supply_chain(supply_chain, image_path=img.get("supplychain")), "sec-SupplyChain")
    ksf_html = with_id(render_key_success_factors(ksf), "sec-KeySuccessFactors")
    rel_html = with_id(render_related_industries(related), "sec-RelatedIndustries")

    cur_year_str = str(datetime.now().year)
    footer = f"""
<footer class="report-footer">
  <div><strong>IBISWorld Industry Report</strong> &nbsp;|&nbsp; {esc(title)} &nbsp;|&nbsp; Code: {esc(str(code))}</div>
  <div><strong>IBISWorld</strong> | &copy; {cur_year_str} IBISWorld Inc. All Rights Reserved.</div>
</footer>"""

    css = build_css()

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(title)} - IBISWorld Report</title>
  <style>{css}</style>
</head>
<body>
{nav_html}
{render_cover(title, code, author, pub_date, year, def_html)}

<div class="page">
  {stats_section}
  {struct_html}
  {exec_section}
  {perf_html}
  {prods_html}
  {markets_html}
  {drivers_html}
  {swot_html}
  {vol_html}
  {lc_html}
  {barriers_html}
  {comp_html}
  {conc_html}
  {buyer_html}
  {sup_html}
  {subs_html}
  {reg_html}
  {asst_html}
  {innov_html}
  {tech_html}
  {act_html}
  {cost_html}
  {kr_html}
  {fr_html}
  {ks_html}
  {locs_html}
  {trade_html}
  {outlook_html}
  {sc_html}
  {ksf_html}
  {rel_html}
</div>
{footer}
</body>
</html>"""


# ─────────────────────────────────────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_report.py <input.json> [output.html]")
        sys.exit(1)

    input_path = sys.argv[1]
    if not os.path.exists(input_path):
        print(f"Error: File not found: {input_path}")
        sys.exit(1)

    output_path = (
        sys.argv[2] if len(sys.argv) >= 3
        else os.path.splitext(input_path)[0] + "_report.html"
    )

    print(f"Reading: {input_path}")
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Generating HTML report...")
    html = generate(data)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    size_kb = os.path.getsize(output_path) / 1024
    print(f"Done! Output written to: {output_path}  ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
