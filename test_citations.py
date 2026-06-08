#!/usr/bin/env python3
"""
Citation Anchor Test
Verifies that every JSON section in SECTION_IDS has a matching id="sec-*"
anchor in the generated HTML, so LLM citations can link directly to sections.

Usage:
    python test_citations.py                         # uses soybean-farming-in.json
    python test_citations.py <input.json>            # custom JSON

How LLM citations work:
    1. Pass SECTION_IDS to the LLM in the system prompt so it knows available anchors.
    2. The LLM cites sections like: [cite:BusinessLocations]
    3. Your app resolves that to: report.html#sec-BusinessLocations
    4. Clicking the link jumps the user to that section in the HTML report.
"""

import json
import sys
import os
import unittest

# Import the generator
sys.path.insert(0, os.path.dirname(__file__))
from generate_report import generate, SECTION_IDS


JSON_FILE = os.path.join(os.path.dirname(__file__), "soybean-farming-in.json")


class TestCitationAnchors(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        json_path = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".json") else JSON_FILE
        if not os.path.exists(json_path):
            raise FileNotFoundError(f"JSON file not found: {json_path}")
        with open(json_path, encoding="utf-8") as f:
            data = json.load(f)
        cls.html = generate(data)
        cls.json_path = json_path

    # ── 1. Every unique anchor ID exists in the generated HTML ──────────────
    def test_all_anchor_ids_present_in_html(self):
        unique_ids = set(SECTION_IDS.values())
        missing = [sid for sid in sorted(unique_ids) if f'id="{sid}"' not in self.html]
        self.assertEqual(
            [], missing,
            f"These section IDs are in SECTION_IDS but missing from the HTML:\n  " +
            "\n  ".join(missing)
        )

    # ── 2. All anchor IDs follow the sec-* naming convention ────────────────
    def test_anchor_id_naming_convention(self):
        bad = [sid for sid in SECTION_IDS.values() if not sid.startswith("sec-")]
        self.assertEqual(
            [], bad,
            f"These anchor IDs don't follow the 'sec-*' convention:\n  " +
            "\n  ".join(bad)
        )

    # ── 3. No duplicate anchor IDs in the HTML ──────────────────────────────
    def test_no_duplicate_anchor_ids_in_html(self):
        import re
        found = re.findall(r'id="(sec-[^"]+)"', self.html)
        seen, dupes = set(), []
        for fid in found:
            if fid in seen:
                dupes.append(fid)
            seen.add(fid)
        self.assertEqual([], dupes, f"Duplicate anchor IDs in HTML: {dupes}")

    # ── 4. Every renderable JSON key maps to an anchor ──────────────────────
    def test_all_renderable_keys_have_section_id(self):
        renderable = [
            "Highlights", "Caption", "KeyStatistics", "IndustryStructure",
            "ExecutiveSummaryAnalysis", "KeyTakeaways", "CurrentPerformanceAnalysis",
            "ProductsAndServicesSegments", "ProductsAndServicesAnalysis",
            "MajorMarketSegments", "MajorMarketsAnalysis", "KeyExternalDrivers",
            "SWOT", "Volatility", "LifeCycle", "BarriersToEntry", "Competition",
            "Concentration", "BuyerPower", "SupplierPower", "Substitutes",
            "Regulation", "Assistance", "Innovation", "TechnologyAndSystems",
            "Activities", "CostStructure", "CostStructureAnalysis",
            "KeyRatios", "FinancialRatios", "BusinessLocations",
            "BusinessLocationsAnalysis", "TradeData", "OutlookAnalysis",
            "SupplyChain", "KeySuccessFactors", "RelatedIndustries",
            "RelatedInternationalIndustries",
        ]
        missing = [k for k in renderable if k not in SECTION_IDS]
        self.assertEqual(
            [], missing,
            f"These JSON keys have no entry in SECTION_IDS:\n  " +
            "\n  ".join(missing)
        )

    # ── 5. Print the full citation map (informational) ──────────────────────
    def test_z_print_citation_map(self):
        """Not a real assertion — prints the citation map for LLM prompt use."""
        html_file = os.path.basename(self.json_path).replace(".json", "_report.html")
        print("\n" + "=" * 62)
        print("CITATION MAP  (pass to LLM as context)")
        print(f"Base HTML file: {html_file}")
        print("=" * 62)
        seen = set()
        for key, anchor in sorted(SECTION_IDS.items()):
            if anchor not in seen:
                status = "OK" if f'id="{anchor}"' in self.html else "MISSING"
                print(f"  [{status}] {key:<35} -> #{anchor}")
                seen.add(anchor)
            else:
                print(f"         {key:<35}   (same anchor: #{anchor})")
        print("=" * 62)
        self.assertTrue(True)


if __name__ == "__main__":
    # Strip the json arg before passing to unittest so it doesn't confuse the runner
    args = [a for a in sys.argv if not a.endswith(".json")]
    unittest.main(argv=args, verbosity=2)
