#!/usr/bin/env python3
"""
Generate procurement policy knowledge base for ODS demo.
Content based on OSC procurement and contracting resources.
"""

import json
from pathlib import Path

OUTPUT_FILE = Path(__file__).parent / "procurement_knowledge_base.json"

ENTRIES = [
    {
        "id": "vendor_registration",
        "category": "procurement",
        "subcategory": "vendor_registration",
        "questions": [
            "How do I register as a state vendor?",
            "How do I become a NY State vendor?",
            "Vendor registration process",
            "Register my business with NY State",
        ],
        "answer": "To register as a New York State vendor:\n\n1. Complete the Vendor Responsibility Questionnaire at https://www.osc.ny.gov/state-vendors/vendrep/file-your-vendor-responsibility-questionnaire\n2. Submit required documentation per OSC requirements\n3. Research existing vendor information at https://www.osc.ny.gov/state-vendors/vendrep/research-vendor-information\n\nDocumentation requirements: https://www.osc.ny.gov/state-vendors/vendrep/vendor-responsibility-documentation",
        "tags": ["vendor", "registration", "OSC"],
    },
    {
        "id": "vendor_responsibility",
        "category": "procurement",
        "subcategory": "vendor_responsibility",
        "questions": [
            "What documentation do I need for vendor responsibility?",
            "Vendor responsibility requirements",
            "Vendor responsibility documentation",
        ],
        "answer": "Vendor Responsibility documentation requirements are published by the Office of the State Comptroller. Key resources:\n\n- Documentation Requirements: https://www.osc.ny.gov/state-vendors/vendrep/vendor-responsibility-documentation\n- Vendor Responsibility Questionnaire: https://www.osc.ny.gov/state-vendors/vendrep/file-your-vendor-responsibility-questionnaire\n\nComplete the questionnaire to expedite registering your business and review documentation requirements.",
        "tags": ["vendor", "responsibility", "documentation"],
    },
    {
        "id": "bid_protest",
        "category": "procurement",
        "subcategory": "bid_protest",
        "questions": [
            "How do I protest a contract award?",
            "Bid protest procedure",
            "Protest a state contract",
        ],
        "answer": "To protest a contract award in New York State:\n\n1. Regulations effective January 25, 2017 establish the administrative bid protest procedure\n2. An interested party may assert to the Office of the State Comptroller (OSC) that the Comptroller should not approve a contract award\n3. How to Protest: https://www.osc.ny.gov/state-agencies/gfo/chapter-xi/xi17-protest-procedures\n4. Search Comptroller's Bid Protest Decisions: https://onlineservices.osc.state.ny.us/bocbp",
        "tags": ["bid", "protest", "contract", "OSC"],
    },
    {
        "id": "procurement_thresholds",
        "category": "procurement",
        "subcategory": "thresholds",
        "questions": [
            "What are the procurement thresholds?",
            "Competitive bidding thresholds",
            "When is competitive bidding required?",
        ],
        "answer": "Procurement thresholds in New York State vary by contract type and amount. Key points:\n\n- State Finance Law Article 11 governs procurement\n- Competitive bidding is generally required above certain dollar thresholds\n- Emergency and sole source procurements have different requirements\n- Consult the Office of General Services (OGS) and OSC for current thresholds\n- State Finance Law, Article 11, Section 163 provides statutory authority",
        "tags": ["thresholds", "competitive", "bidding"],
    },
    {
        "id": "contract_oversight",
        "category": "procurement",
        "subcategory": "oversight",
        "questions": [
            "What is the Comptroller's role in contract oversight?",
            "OSC contract approval",
            "Comptroller contract review",
        ],
        "answer": "The Office of the State Comptroller (OSC) provides independent review of State contracts:\n\n- Independent review deters waste, fraud, and abuse in contracting\n- Comptroller DiNapoli provides annual updates on contract oversight importance\n- Oversight Report: https://www.osc.ny.gov/state-agencies/contracts/oversight\n- Some contracts require OSC approval; others are approved by agencies",
        "tags": ["oversight", "Comptroller", "OSC"],
    },
    {
        "id": "active_contracts",
        "category": "procurement",
        "subcategory": "contract_search",
        "questions": [
            "Where can I search active contracts?",
            "Find state contracts",
            "Search NY State contracts",
        ],
        "answer": "Search New York State contracts:\n\n- Open Book NY Contract Search: http://wwe2.osc.state.ny.us/transparency/contracts/contractsearch.cfm (260,000+ contracts since April 2012)\n- State Contracts by the Numbers: https://www.osc.ny.gov/state-agencies/contracts/by-the-numbers\n- PSA Active Contracts Report (Excel/PDF): Published annually by OSC",
        "tags": ["contracts", "search", "Open Book NY"],
    },
    {
        "id": "mwbe",
        "category": "procurement",
        "subcategory": "mwbe",
        "questions": [
            "What are MWBE requirements for state contracts?",
            "Minority and women owned business",
            "MWBE contracting",
        ],
        "answer": "New York State has MWBE (Minority and Women-Owned Business Enterprise) goals for state contracting:\n\n- MWBE initiatives support diversity in procurement\n- See OSC and OGS resources for current goals and certification\n- Procurement opportunities: https://www.osc.ny.gov/procurement-opportunities",
        "tags": ["MWBE", "diversity", "procurement"],
    },
    {
        "id": "centralized_contracts",
        "category": "procurement",
        "subcategory": "centralized",
        "questions": [
            "What are centralized contracts?",
            "Agency purchases from centralized contracts",
            "OGS centralized contracts",
        ],
        "answer": "Centralized contracts are contracts established by the Office of General Services (OGS) that state agencies can use:\n\n- Agencies make purchases from these pre-approved contracts\n- PSA Report includes 'Agency Purchases from Centralized Contracts'\n- Reduces procurement time for common goods and services",
        "tags": ["centralized", "OGS", "contracts"],
    },
]


def main():
    with open(OUTPUT_FILE, "w") as f:
        json.dump(ENTRIES, f, indent=2)
    print(f"✅ Generated {len(ENTRIES)} procurement KB entries")
    print(f"📁 Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
