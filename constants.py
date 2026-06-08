"""Shared constants for the IBISWorld HTML report generator."""

CHART_COLORS = [
    "#003366", "#F7901E", "#2A7ACD", "#27AE60", "#8E44AD",
    "#E74C3C", "#0097A7", "#F39C12", "#16A085", "#2980B9",
]

# Maps lowercase JSON Image Name → canonical file name used in IMAGES_DIR
IMAGE_SECTION_MAP = {
    "revenue":                   "Revenue",
    "employees":                 "Employees",
    "businesses":                "Businesses",
    "profitmargin":              "ProfitMargin",
    "establishments":            "Establishments",
    "lifecycle":                 "LifeCycle",
    "productsandservices":       "ProductsAndServices",
    "majormarkets":              "MajorMarkets",
    "internationaltradeimports": "InternationalTradeImports",
    "internationaltradeexports": "InternationalTradeExports",
    "marketshareconcentration":  "MarketShareConcentration",
    "companymarketshare":        "CompanyMarketShare",
    "coststructure":             "CostStructure",
    "supplychain":               "SupplyChain",
}

IMAGES_DIR = "images"   # relative path from output HTML to chart images folder

LEVEL_CLASS = {
    "High":      "level-high",
    "Moderate":  "level-moderate",
    "Low":       "level-low",
    "Growth":    "level-growth",
    "Mature":    "level-mature",
    "Declining": "level-declining",
}

TREND_CLASS = {
    "Increasing": "trend-up",
    "Decreasing": "trend-down",
    "Steady":     "trend-steady",
}

# Maps every renderable JSON section key → its HTML anchor id.
# Combined sections share the same anchor.
# Use as: f"{report.html}#{SECTION_IDS[json_key]}"
SECTION_IDS: dict[str, str] = {
    "Highlights":                     "sec-Highlights",
    "Caption":                        "sec-Highlights",
    "KeyStatistics":                  "sec-KeyStatistics",
    "IndustryStructure":              "sec-IndustryStructure",
    "ExecutiveSummaryAnalysis":       "sec-ExecutiveSummary",
    "KeyTakeaways":                   "sec-ExecutiveSummary",
    "CurrentPerformanceAnalysis":     "sec-CurrentPerformance",
    "ProductsAndServicesSegments":    "sec-ProductsAndServices",
    "ProductsAndServicesAnalysis":    "sec-ProductsAndServices",
    "MajorMarketSegments":            "sec-MajorMarkets",
    "MajorMarketsAnalysis":           "sec-MajorMarkets",
    "KeyExternalDrivers":             "sec-KeyExternalDrivers",
    "SWOT":                           "sec-SWOT",
    "Volatility":                     "sec-Volatility",
    "LifeCycle":                      "sec-LifeCycle",
    "BarriersToEntry":                "sec-BarriersToEntry",
    "Competition":                    "sec-Competition",
    "Concentration":                  "sec-Concentration",
    "BuyerPower":                     "sec-BuyerPower",
    "SupplierPower":                  "sec-SupplierPower",
    "Substitutes":                    "sec-Substitutes",
    "Regulation":                     "sec-Regulation",
    "Assistance":                     "sec-Assistance",
    "Innovation":                     "sec-Innovation",
    "TechnologyAndSystems":           "sec-TechnologyAndSystems",
    "Activities":                     "sec-Activities",
    "CostStructure":                  "sec-CostStructure",
    "CostStructureAnalysis":          "sec-CostStructure",
    "KeyRatios":                      "sec-KeyRatios",
    "FinancialRatios":                "sec-FinancialRatios",
    "BusinessLocations":              "sec-BusinessLocations",
    "BusinessLocationsAnalysis":      "sec-BusinessLocations",
    "TradeData":                      "sec-TradeData",
    "OutlookAnalysis":                "sec-OutlookAnalysis",
    "SupplyChain":                    "sec-SupplyChain",
    "KeySuccessFactors":              "sec-KeySuccessFactors",
    "RelatedIndustries":              "sec-RelatedIndustries",
    "RelatedInternationalIndustries": "sec-RelatedIndustries",
}
