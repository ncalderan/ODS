#!/usr/bin/env python3
"""
Generate realistic NY State procurement/contract data for ODS demo.

Based on OSC PSA Active Contracts structure.
"""

import json
import random
from datetime import datetime, timedelta
from faker import Faker
from pathlib import Path

fake = Faker()
Faker.seed(43)
random.seed(43)

OUTPUT_FILE = Path(__file__).parent / "contracts.json"
NUM_CONTRACTS = 3000

# NY State agencies (from PSA reports)
AGENCIES = [
    "Office of Information Technology Services",
    "Department of Motor Vehicles",
    "Department of Health",
    "Department of Education",
    "Department of Finance",
    "Department of Transportation",
    "Department of Environmental Conservation",
    "Department of Labor",
    "Department of Corrections",
    "Department of State",
    "Department of Taxation and Finance",
    "Department of Public Service",
    "Office of General Services",
    "Division of Criminal Justice Services",
    "Office of Children and Family Services",
]

BUSINESS_UNITS = [
    "Enterprise Technology",
    "Infrastructure",
    "Applications",
    "Security",
    "Operations",
    "Procurement",
    "Administration",
    "Program Management",
]

CONTRACT_CATEGORIES = [
    "Consultant",
    "Professional Services",
    "Technology",
    "Construction",
    "Commodities",
    "Equipment",
    "Maintenance",
]

METHODS_OF_AWARD = [
    "Competitive",
    "Sole Source",
    "Emergency",
    "Piggyback",
    "Centralized Contract",
]

# Vendor company suffixes
VENDOR_SUFFIXES = [
    "LLC", "Inc", "Corp", "Ltd", "Solutions", "Services", "Group",
    "Associates", "Partners", "Technologies", "Consulting"
]

# Contract description templates by category
DESCRIPTIONS = {
    "Consultant": [
        "IT consulting services for enterprise system modernization",
        "Management consulting for process improvement",
        "Technical advisory services for infrastructure assessment",
        "Business analysis and requirements gathering",
    ],
    "Professional Services": [
        "Legal services for contract review",
        "Audit and compliance services",
        "Human resources consulting",
        "Financial advisory services",
    ],
    "Technology": [
        "Software licensing and maintenance",
        "Cloud infrastructure services",
        "Network equipment and support",
        "Cybersecurity solutions",
    ],
    "Construction": [
        "Building renovation and repair",
        "Facility maintenance services",
        "HVAC system installation",
        "Electrical upgrades",
    ],
    "Commodities": [
        "Office supplies and equipment",
        "Fleet vehicle procurement",
        "Medical supplies",
        "IT hardware procurement",
    ],
    "Equipment": [
        "Computer hardware procurement",
        "Telecommunications equipment",
        "Laboratory equipment",
        "Security systems",
    ],
    "Maintenance": [
        "Facility maintenance contract",
        "Equipment maintenance and repair",
        "Landscaping services",
        "Janitorial services",
    ],
}


def generate_vendor_name():
    """Generate realistic vendor name."""
    base = fake.company()
    if random.random() < 0.6:
        suffix = random.choice(VENDOR_SUFFIXES)
        if suffix not in base:
            return f"{base} {suffix}"
    return base


def generate_contract():
    """Generate a single contract."""
    category = random.choice(CONTRACT_CATEGORIES)
    agency = random.choice(AGENCIES)
    business_unit = random.choice(BUSINESS_UNITS)
    method = random.choice(METHODS_OF_AWARD)

    # Contract amount: $10K to $5M, weighted toward lower
    amount = random.choices(
        [random.uniform(10_000, 100_000), random.uniform(100_000, 500_000),
         random.uniform(500_000, 2_000_000), random.uniform(2_000_000, 5_000_000)],
        weights=[0.5, 0.3, 0.15, 0.05]
    )[0]
    amount = round(amount, 2)

    # Expenditures: 0-90% of contract amount
    expenditures = round(amount * random.uniform(0, 0.9), 2)

    # Dates: contracts span 1-5 years
    end_date = fake.date_between(start_date="-1y", end_date="+4y")
    duration_days = random.randint(365, 1825)
    start_date = end_date - timedelta(days=duration_days)
    approval_date = start_date - timedelta(days=random.randint(7, 90))

    # Status
    status = "active" if end_date > datetime.now().date() else "expired"

    # Number of bids (for competitive)
    num_bids = random.randint(1, 12) if method == "Competitive" else (random.randint(1, 3) if method == "Sole Source" else 0)

    contract = {
        "contract_id": f"C-{approval_date.year}-{random.randint(100000, 999999)}",
        "contract_number": f"C{approval_date.strftime('%y')}{random.randint(1000000, 9999999)}",
        "vendor_name": generate_vendor_name(),
        "vendor_address": fake.address().replace("\n", ", "),
        "agency": agency,
        "business_unit": business_unit,
        "description": random.choice(DESCRIPTIONS.get(category, DESCRIPTIONS["Consultant"])),
        "contract_amount": amount,
        "expenditures_to_date": expenditures,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "approval_date": approval_date.isoformat(),
        "approver": random.choice(["OSC", "Agency"]),
        "contract_category": category,
        "method_of_award": method,
        "number_of_bids": num_bids,
        "status": status,
        "created_date": datetime.combine(approval_date, datetime.min.time()).isoformat() + "Z",
    }
    return contract


def main():
    print(f"Generating {NUM_CONTRACTS} contracts...")
    contracts = []
    for i in range(NUM_CONTRACTS):
        if (i + 1) % 500 == 0:
            print(f"  Generated {i + 1}/{NUM_CONTRACTS}...")
        contracts.append(generate_contract())

    with open(OUTPUT_FILE, "w") as f:
        json.dump(contracts, f, indent=2)

    print(f"\n✅ Generated {NUM_CONTRACTS} contracts")
    print(f"📁 Saved to: {OUTPUT_FILE}")

    # Summary
    by_agency = {}
    by_category = {}
    total_value = 0
    for c in contracts:
        by_agency[c["agency"]] = by_agency.get(c["agency"], 0) + 1
        by_category[c["contract_category"]] = by_category.get(c["contract_category"], 0) + 1
        total_value += c["contract_amount"]

    print("\n📊 Summary:")
    print(f"  Total contract value: ${total_value:,.0f}")
    print(f"  By status: active={sum(1 for c in contracts if c['status']=='active')}, expired={sum(1 for c in contracts if c['status']=='expired')}")
    print(f"  Top agencies: {sorted(by_agency.items(), key=lambda x: -x[1])[:5]}")


if __name__ == "__main__":
    main()
