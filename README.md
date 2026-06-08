# IBISWorld HTML Report Generator

A Python utility that reads an IBISWorld industry report JSON response and generates a fully populated, self-contained HTML report.

---

## Files

| File | Purpose |
|---|---|
| `generate_report.py` | Main generator — reads JSON, outputs HTML |
| `ibis_template.html` | Blank HTML template with IBISWorld-style CSS (for reference/design) |
| `images/` | Place IBISWorld chart PNG files here (see `images/README.txt`) |
| `soybean-farming-in.json` | Example source JSON (Soybean Farming in the US) |
| `soybean-report-test.html` | Example generated output |

---

## Usage

```
python generate_report.py <input.json> [output.html]
```

If `output.html` is omitted, the output file is named `<input>_report.html`.

**Example:**
```
python generate_report.py soybean-farming-in.json soybean-report.html
```

No external dependencies — uses Python standard library only (`json`, `math`, `sys`, `os`, `datetime`).

---

## Chart Images

The generator automatically picks up IBISWorld chart images from the `images/` folder. Place PNG files named exactly as the `Name` field in the JSON `Images` section:

| Filename | Section it appears in |
|---|---|
| `Revenue.png` | Key Trend Charts strip |
| `Employees.png` | Key Trend Charts strip |
| `Businesses.png` | Key Trend Charts strip |
| `ProfitMargin.png` | Key Trend Charts strip |
| `Establishments.png` | Key Trend Charts strip |
| `LifeCycle.png` | Life Cycle section |
| `ProductsAndServices.png` | Products & Services section |
| `MajorMarkets.png` | Major Markets section |
| `InternationalTradeExports.png` | International Trade section |
| `InternationalTradeImports.png` | International Trade section |
| `MarketShareConcentration.png` | Industry Structure section |
| `CompanyMarketShare.png` | Industry Structure section |
| `CostStructure.png` | Cost Structure section |
| `SupplyChain.png` | Supply Chain section |

If an image file is missing, a styled placeholder is shown instead — the report still renders cleanly.

---

## JSON Section Mapping

The table below shows how every JSON section from the IBISWorld API response maps to the generated HTML.

### Cover Page

| JSON Section | HTML Output |
|---|---|
| `Title`, `Code`, `Author`, `PublicationDate`, `Year` | Report header metadata |
| `Definition` | Industry definition paragraph below the title |

---

### Group 1 — At a Glance

| JSON Section | HTML Output |
|---|---|
| `Highlights` | KPI strip — 4 stat cards (Revenue, Profit, Employees, Businesses) |
| `Caption` | Subheading/descriptor text |
| `KeyStatistics` | Historical + forecast data table + 5-image trend chart grid |

---

### Group 2 — Industry Overview

| JSON Section | HTML Output |
|---|---|
| `IndustryStructure` | Characteristics table (Barriers, Capital Intensity, Competition, etc.) + MarketShareConcentration & CompanyMarketShare images |
| `ExecutiveSummaryAnalysis` | Executive Summary analysis blocks |
| `KeyTakeaways` | Takeaway bullets grouped by chapter |

---

### Group 3 — Performance

| JSON Section | HTML Output |
|---|---|
| `CurrentPerformanceAnalysis` | Analysis blocks with headlines and body text |
| `ProductsAndServicesSegments` + `ProductsAndServicesAnalysis` | Segment legend + ProductsAndServices chart image + analysis |
| `MajorMarketSegments` + `MajorMarketsAnalysis` | Segment legend + MajorMarkets chart image + analysis |
| `KeyExternalDrivers` | Driver cards (name, level, trend, description) |
| `SWOT` | 2×2 grid — Strengths, Weaknesses, Opportunities, Threats |

---

### Group 4 — Industry Characteristics

| JSON Section | HTML Output |
|---|---|
| `Volatility` | Analysis section with Level/Trend badges |
| `LifeCycle` | Analysis + LifeCycle chart image |
| `BarriersToEntry` | Analysis section |
| `Competition` | Analysis section |
| `Concentration` | Analysis + MarketShareConcentration image |
| `BuyerPower` | Analysis section with Level/Trend badges |
| `SupplierPower` | Analysis section with Level/Trend badges |
| `Substitutes` | Analysis section |
| `Regulation` | Analysis section |
| `Assistance` | Analysis section |
| `Innovation` | Analysis + Level/Trend badges |
| `TechnologyAndSystems` | Analysis + Level/Trend badges |
| `Activities` | Tag chip list of key product activities |

---

### Group 5 — Financial Data

| JSON Section | HTML Output |
|---|---|
| `CostStructure` + `CostStructureAnalysis` | CostStructure image + horizontal bar chart + analysis text |
| `KeyRatios` | Time-series table (most recent 10 years, 10 metrics) |
| `FinancialRatios` | Grouped tables per ratio category, "All Asset Sizes" view, most recent 5 years |

---

### Group 6 — Geography & Trade

| JSON Section | HTML Output |
|---|---|
| `BusinessLocations` + `BusinessLocationsAnalysis` | Horizontal bar chart by state + analysis text |
| `TradeData` (with `Imports`/`Exports` sub-fields) | Two-column section — Exports chart image + Imports chart image + country breakdowns |

---

### Group 7 — Outlook & Operations

| JSON Section | HTML Output |
|---|---|
| `OutlookAnalysis` | Analysis blocks |
| `SupplyChain` | SupplyChain diagram image + Suppliers/Buyers flow layout |
| `KeySuccessFactors` | Grouped factor list by chapter |

---

### Group 8 — Reference

| JSON Section | HTML Output |
|---|---|
| `RelatedIndustries` + `RelatedInternationalIndustries` | Card list with industry name, code, and relationship type |

---

### Excluded Sections

| JSON Section | Reason |
|---|---|
| `ExternalImpactsQuestions` | IBISWorld Advisor tool — prompts for analyst–client conversations, not report narrative |
| `InternalIssuesQuestions` | IBISWorld Advisor tool — internal diagnostic questions |
| `RoleSpecificQuestions` | IBISWorld Advisor tool — role-tagged consulting questions |
| `Images` | Used internally to build the image path map — not rendered directly |
