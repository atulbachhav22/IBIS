"""Inline CSS for the IBISWorld self-contained HTML report."""


def build_css() -> str:
    return """
    :root {
      --navy:#003366;--navy-dark:#001F40;--navy-mid:#1B4F82;
      --orange:#F7901E;--orange-lt:#FFF3E0;--blue-accent:#2A7ACD;
      --teal:#0097A7;--green:#2E7D32;--red:#C62828;--amber:#E65100;
      --bg:#F2F5F9;--card:#FFFFFF;--border:#D6DDE8;
      --text:#1A1A2E;--muted:#5A6A80;
      --tag-high:#FDECEA;--tag-high-fg:#C62828;
      --tag-mod:#FFF8E1;--tag-mod-fg:#E65100;
      --tag-low:#E8F5E9;--tag-low-fg:#2E7D32;
      --tag-growth:#E3F2FD;--tag-growth-fg:#1565C0;
      --font:'Segoe UI',Arial,Helvetica,sans-serif;
    }
    *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
    html{scroll-behavior:smooth}
    body{font-family:var(--font);font-size:14px;color:var(--text);background:var(--bg);line-height:1.55}
    p{margin-bottom:.75em}p:last-child{margin-bottom:0}
    h1,h2,h3,h4,h5{font-weight:600;line-height:1.25}
    a{color:var(--blue-accent);text-decoration:none}

    /* ── Navigation ── */
    .top-bar{position:sticky;top:0;z-index:100;background:var(--navy-dark);padding:0 28px;
      display:flex;align-items:center;justify-content:space-between;height:48px;
      box-shadow:0 2px 8px rgba(0,0,0,.35)}
    .top-bar-brand{font-size:18px;font-weight:700;color:#fff;letter-spacing:.5px}
    .top-bar-brand span{color:var(--orange)}
    .top-bar-nav{display:flex;gap:2px}
    .top-bar-nav a{color:rgba(255,255,255,.75);font-size:12px;font-weight:500;padding:0 12px;
      height:48px;display:flex;align-items:center;border-bottom:3px solid transparent;
      transition:all .2s;text-decoration:none}
    .top-bar-nav a:hover{color:#fff;border-bottom-color:var(--orange)}

    /* ── Cover ── */
    .cover{background:linear-gradient(135deg,var(--navy-dark) 0%,var(--navy) 60%,var(--navy-mid) 100%);
      color:#fff;padding:48px 40px 44px;position:relative;overflow:hidden}
    .cover::after{content:'';position:absolute;right:-60px;top:-60px;width:340px;height:340px;
      border-radius:50%;background:rgba(255,255,255,.04);pointer-events:none}
    .cover-inner{max-width:920px;position:relative;z-index:1}
    .cover-badge{display:inline-flex;align-items:center;gap:8px;
      background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);border-radius:20px;
      padding:4px 14px;font-size:12px;color:rgba(255,255,255,.85);margin-bottom:18px}
    .code-dot{width:8px;height:8px;border-radius:50%;background:var(--orange);display:inline-block}
    .cover-title{font-size:30px;font-weight:700;line-height:1.2;margin-bottom:10px;max-width:700px}
    .cover-subtitle{font-size:14px;color:rgba(255,255,255,.65);display:flex;flex-wrap:wrap;gap:18px;margin-top:14px}
    .cover-subtitle span{display:flex;align-items:center;gap:5px}
    .sep{color:rgba(255,255,255,.25)}
    .cover-definition{margin-top:24px;background:rgba(255,255,255,.08);border-left:3px solid var(--orange);
      border-radius:0 6px 6px 0;padding:14px 16px;font-size:13.5px;color:rgba(255,255,255,.85);max-width:800px}

    /* ── Page layout ── */
    .page{max-width:1040px;margin:0 auto;padding:28px 20px}
    .section{margin-bottom:28px}
    .section-head{display:flex;align-items:center;gap:10px;margin-bottom:16px}
    .section-head h2{font-size:17px;color:var(--navy);text-transform:uppercase;letter-spacing:.6px}
    .section-head::after{content:'';flex:1;height:2px;background:linear-gradient(90deg,var(--border) 0%,transparent 100%)}
    .section-icon{width:28px;height:28px;border-radius:6px;background:var(--navy);display:flex;align-items:center;justify-content:center;flex-shrink:0}
    .card{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:20px 22px}
    .card+.card{margin-top:14px}
    .two-col{display:grid;grid-template-columns:1fr 1fr;gap:20px}
    .divider{height:1px;background:var(--border);margin:16px 0}
    .footnote{font-size:11px;color:var(--muted);margin-top:10px}

    /* ── KPI / Highlights ── */
    .highlights-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}
    .highlight-card{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:14px 16px;position:relative;overflow:hidden}
    .highlight-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--navy)}
    .hc-label{font-size:11px;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:.5px;margin-bottom:6px}
    .hc-value{font-size:22px;font-weight:700;color:var(--navy);line-height:1;margin-bottom:2px}
    .hc-unit{font-size:12px;color:var(--muted)}
    .hc-growth{margin-top:8px;display:flex;gap:8px;flex-wrap:wrap}
    .g-item{font-size:11px;padding:2px 7px;border-radius:10px;font-weight:600}
    .g-pos{background:#E8F5E9;color:var(--green)}
    .g-neg{background:#FDECEA;color:var(--red)}
    .g-neu{background:#F3F4F6;color:var(--muted)}
    .kpi-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:14px}
    .kpi-card{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:18px 18px 14px;border-top:4px solid var(--navy)}
    .kpi-card.accent{border-top-color:var(--orange)}
    .kpi-label{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;font-weight:600;margin-bottom:6px}
    .kpi-value{font-size:26px;font-weight:700;color:var(--navy);line-height:1}
    .kpi-unit{font-size:13px;color:var(--muted);margin-top:2px}
    .kpi-change{margin-top:10px;font-size:12px;font-weight:600;display:flex;align-items:center;gap:4px}
    .kpi-change.pos{color:var(--green)}.kpi-change.neg{color:var(--red)}

    /* ── Industry structure table ── */
    .struct-table{width:100%;border-collapse:collapse;font-size:13px}
    .struct-table th{background:var(--navy);color:#fff;text-align:left;padding:9px 14px;font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.4px}
    .struct-table td{padding:9px 14px;border-bottom:1px solid var(--border);vertical-align:middle}
    .struct-table tr:last-child td{border-bottom:none}
    .struct-table tr:nth-child(even) td{background:#F8FAFC}

    /* ── Badges ── */
    .level-badge{display:inline-flex;align-items:center;gap:5px;padding:3px 10px;border-radius:12px;font-size:11.5px;font-weight:600}
    .level-high{background:var(--tag-high);color:var(--tag-high-fg)}
    .level-moderate{background:var(--tag-mod);color:var(--tag-mod-fg)}
    .level-low{background:var(--tag-low);color:var(--tag-low-fg)}
    .level-growth{background:var(--tag-growth);color:var(--tag-growth-fg)}
    .level-mature{background:#F3E5F5;color:#6A1B9A}
    .level-declining{background:#FDECEA;color:#C62828}
    .trend-badge{display:inline-flex;align-items:center;gap:4px;font-size:11px;color:var(--muted);font-weight:500}
    .trend-up::before{content:'\\25B2';color:var(--red);font-size:9px}
    .trend-down::before{content:'\\25BC';color:var(--green);font-size:9px}
    .trend-steady::before{content:'\\25CF';color:var(--blue-accent);font-size:9px}

    /* ── SWOT ── */
    .swot-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    .swot-box{border-radius:8px;padding:16px 18px}
    .swot-s{background:#E8F5E9;border:1px solid #A5D6A7}
    .swot-w{background:#FDECEA;border:1px solid #EF9A9A}
    .swot-o{background:#E3F2FD;border:1px solid #90CAF9}
    .swot-t{background:#FFF8E1;border:1px solid #FFE082}
    .swot-head{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.6px;margin-bottom:10px}
    .swot-s .swot-head{color:#1B5E20}.swot-w .swot-head{color:#B71C1C}
    .swot-o .swot-head{color:#0D47A1}.swot-t .swot-head{color:#E65100}
    .swot-list{list-style:none}
    .swot-list li{padding:4px 0;font-size:13px;display:flex;align-items:flex-start;gap:6px}
    .swot-list li::before{content:'\\2014';opacity:.4;flex-shrink:0}

    /* ── Drivers ── */
    .driver-card{border:1px solid var(--border);border-radius:8px;overflow:hidden;margin-bottom:12px}
    .driver-head{background:var(--navy);color:#fff;padding:11px 16px;display:flex;align-items:center;justify-content:space-between}
    .d-title{font-size:14px;font-weight:600}
    .d-badges{display:flex;gap:8px;align-items:center}
    .d-weight{font-size:11px;background:rgba(255,255,255,.15);border-radius:10px;padding:2px 9px}
    .d-effect{font-size:11px;border-radius:10px;padding:2px 9px;font-weight:600}
    .d-pos{background:#E8F5E9;color:#2E7D32}.d-neg{background:#FDECEA;color:#C62828}
    .driver-body{padding:14px 16px;font-size:13.5px;line-height:1.6}

    /* ── Analysis blocks ── */
    .analysis-section{margin-bottom:18px}
    .analysis-headline{font-size:14.5px;font-weight:700;color:var(--navy);margin-bottom:10px;padding-left:10px;border-left:3px solid var(--orange)}
    .analysis-body{font-size:13.5px;line-height:1.65;color:var(--text)}

    /* ── Charts ── */
    .chart-row{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
    .chart-wrap{padding:10px}
    .chart-title{font-size:12px;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.5px;margin-bottom:10px}
    .donut-wrap{display:flex;gap:20px;align-items:center}
    .donut-legend{flex:1}
    .legend-item{display:flex;align-items:center;gap:8px;margin-bottom:7px;font-size:12.5px}
    .legend-dot{width:12px;height:12px;border-radius:3px;flex-shrink:0}
    .legend-pct{margin-left:auto;font-weight:700;color:var(--navy)}
    .cost-row{display:flex;align-items:center;gap:10px;margin-bottom:9px}
    .cost-label{width:130px;flex-shrink:0;font-size:12.5px;color:var(--text)}
    .cost-bar-bg{flex:1;height:20px;background:#EDF1F7;border-radius:4px;overflow:hidden}
    .cost-bar-fill{height:100%;border-radius:4px;display:flex;align-items:center;justify-content:flex-end;padding-right:6px;font-size:11px;font-weight:700;color:#fff;min-width:28px}

    /* ── Stats table ── */
    .stats-table{width:100%;border-collapse:collapse;font-size:12.5px}
    .stats-table th{background:var(--navy);color:#fff;padding:8px 12px;font-size:11px;font-weight:600;text-align:right;text-transform:uppercase;letter-spacing:.4px}
    .stats-table th:first-child{text-align:left}
    .stats-table td{padding:8px 12px;text-align:right;border-bottom:1px solid var(--border)}
    .stats-table td:first-child{text-align:left;font-weight:600;color:var(--navy)}
    .stats-table tr:nth-child(even) td{background:#F8FAFC}
    .stats-table tr:last-child td{border-bottom:none}
    .yr-cur{background:#FFF8E1 !important;font-weight:700}
    .yr-fct{color:var(--muted);font-style:italic}

    /* ── Locations / Trade bars ── */
    .loc-row{display:flex;align-items:center;gap:10px;margin-bottom:8px}
    .loc-name{width:110px;flex-shrink:0;font-size:12.5px}
    .loc-region{font-size:10.5px;color:var(--muted)}
    .loc-bar-bg{flex:1;height:18px;background:#EDF1F7;border-radius:4px;overflow:hidden}
    .loc-bar-fill{height:100%;background:var(--blue-accent);border-radius:4px;display:flex;align-items:center;justify-content:flex-end;padding-right:6px;font-size:11px;color:#fff;font-weight:700;min-width:28px}

    /* ── Takeaways ── */
    .takeaways-chapter{margin-bottom:18px}
    .takeaways-chapter-head{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.5px;color:var(--orange);margin-bottom:8px;padding-bottom:6px;border-bottom:1px solid var(--border)}
    .takeaway-item{padding:10px 14px;background:#F8FAFC;border-left:3px solid var(--navy);border-radius:0 6px 6px 0;margin-bottom:8px;font-size:13.5px;line-height:1.55}
    .takeaway-item strong{color:var(--navy)}

    /* ── Supply chain ── */
    .supply-chain{display:flex;gap:0;align-items:stretch}
    .sc-column{flex:1;padding:14px}
    .sc-column:not(:last-child){border-right:2px dashed var(--border)}
    .sc-column-head{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.5px;color:var(--muted);margin-bottom:10px;padding-bottom:6px;border-bottom:1px solid var(--border)}
    .sc-item{background:var(--bg);border:1px solid var(--border);border-radius:6px;padding:8px 10px;margin-bottom:6px;font-size:12px;color:var(--text)}
    .sc-tier2{opacity:.75;font-size:11.5px;margin-left:8px}
    .sc-industry-col{background:var(--navy);color:#fff;border-radius:8px}
    .sc-industry-col .sc-column-head{color:rgba(255,255,255,.6);border-bottom-color:rgba(255,255,255,.15)}
    .sc-industry-col .sc-item{background:rgba(255,255,255,.12);border-color:rgba(255,255,255,.2);color:#fff;font-weight:600}

    /* ── Key Success Factors ── */
    .ksf-chapter{margin-bottom:16px}
    .ksf-chapter-head{font-size:12.5px;font-weight:700;color:var(--navy);margin-bottom:8px;display:flex;align-items:center;gap:8px}
    .ksf-chapter-head::before{content:'';width:16px;height:16px;border-radius:50%;background:var(--orange);flex-shrink:0}
    .ksf-item{padding:10px 14px 10px 20px;border-left:3px solid var(--border);margin-bottom:6px}
    .ksf-item .ksf-title{font-weight:600;font-size:13px;margin-bottom:4px}
    .ksf-item .ksf-body{font-size:12.5px;color:var(--muted)}

    /* ── Related industries ── */
    .related-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
    .related-item{border:1px solid var(--border);border-radius:6px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}
    .ri-code{font-size:10px;font-weight:700;color:var(--orange);text-transform:uppercase;letter-spacing:.5px}
    .ri-title{font-size:13px;font-weight:600;color:var(--navy);line-height:1.3}
    .ri-date{font-size:11px;color:var(--muted)}
    .related-section-head{font-size:12px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;margin:14px 0 8px}
    .caption-box{background:var(--orange-lt);border:1px solid #FFD0A0;border-radius:6px;padding:14px 18px;font-size:14px;font-weight:600;color:var(--amber);margin-bottom:20px;line-height:1.4}

    /* ── Footer ── */
    .report-footer{background:var(--navy-dark);color:rgba(255,255,255,.5);padding:22px 40px;font-size:11.5px;display:flex;justify-content:space-between;align-items:center;margin-top:40px}
    .report-footer strong{color:rgba(255,255,255,.8)}

    /* ── Image chart styles ── */
    .chart-img-box{border:1px solid var(--border);border-radius:8px;overflow:hidden;background:#f8fafc;position:relative}
    .section-chart-img{width:100%;max-width:100%;display:block;object-fit:contain;background:#f8fafc}
    .img-missing{display:none;align-items:center;justify-content:center;min-height:120px;
      background:linear-gradient(135deg,#f0f4f9,#e8edf3);color:#8A9BB0;font-size:13px;
      font-style:italic;flex-direction:column;gap:6px;padding:20px;text-align:center}
    .chart-img-caption{font-size:11px;color:var(--muted);text-align:center;padding:6px 10px;
      border-top:1px solid var(--border);background:#fafbfd}
    .img-chart-wrap{display:flex;flex-direction:column;gap:10px}
    .leg-rev{color:var(--muted);font-size:11px}
    .stat-img-card{display:flex;flex-direction:column;gap:6px}
    .stat-imgs-row{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:10px}

    /* ── Trade section ── */
    .trade-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}
    .trade-col{display:flex;flex-direction:column;gap:8px}

    /* ── Responsive ── */
    @media(max-width:760px){
      .kpi-strip{grid-template-columns:1fr 1fr}
      .swot-grid{grid-template-columns:1fr}
      .chart-row{grid-template-columns:1fr}
      .two-col{grid-template-columns:1fr}
      .supply-chain{flex-direction:column}
      .top-bar-nav{display:none}
      .stat-imgs-row{grid-template-columns:1fr 1fr}
      .trade-grid{grid-template-columns:1fr}
    }
"""
