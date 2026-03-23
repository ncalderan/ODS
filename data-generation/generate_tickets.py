#!/usr/bin/env python3
"""
Generate realistic IT Service Ticket data for ODS demo.

This script generates ticket data with:
- Realistic categories, priorities, statuses
- Correlated employee IDs (for future HR data correlation)
- Time-based distribution over the last 30 days
- Various departments and locations
"""

import json
import random
from datetime import datetime, timedelta
from faker import Faker
from pathlib import Path

fake = Faker()
Faker.seed(42)  # For reproducibility
random.seed(42)

# Configuration
OUTPUT_FILE = Path(__file__).parent / "tickets.json"
NUM_TICKETS = 5000
DAYS_BACK = 30

# Ticket categories and subcategories
CATEGORIES = {
    "hardware": ["laptop", "desktop", "printer", "monitor", "keyboard", "mouse", "phone"],
    "software": ["email", "office_suite", "browser", "antivirus", "custom_app"],
    "network": ["vpn", "wifi", "internet", "network_access", "firewall"],
    "access": ["password_reset", "account_creation", "permissions", "mfa_setup"],
    "other": ["general_inquiry", "training", "documentation", "other"]
}

# Priority distribution (weighted)
PRIORITIES = {
    "low": 0.3,
    "medium": 0.4,
    "high": 0.2,
    "critical": 0.1
}

# Status distribution
STATUSES = {
    "open": 0.15,
    "in_progress": 0.20,
    "pending": 0.10,
    "resolved": 0.50,
    "escalated": 0.05
}

# NY State Departments
DEPARTMENTS = [
    "Department of Motor Vehicles",
    "Department of Health",
    "Department of Education",
    "Department of Finance",
    "Department of Transportation",
    "Department of Environmental Conservation",
    "Department of Labor",
    "Department of Corrections",
    "Office of Information Technology Services",
    "Department of State",
    "Department of Taxation and Finance",
    "Department of Public Service"
]

# NY State Locations
LOCATIONS = [
    "Albany",
    "New York City",
    "Buffalo",
    "Rochester",
    "Syracuse",
    "Yonkers",
    "White Plains",
    "Poughkeepsie"
]

# IT Support Teams
SUPPORT_TEAMS = [
    "IT Support - Tier 1",
    "IT Support - Tier 2",
    "IT Support - Tier 3",
    "Network Support",
    "Security Team",
    "Application Support"
]

# Common ticket subjects by category
TICKET_SUBJECTS = {
    "hardware": [
        "Laptop screen is black",
        "Printer not printing",
        "Keyboard keys not working",
        "Monitor display issues",
        "Desktop computer won't start",
        "Phone not connecting",
        "Mouse cursor frozen"
    ],
    "software": [
        "Cannot access email",
        "Office application crashing",
        "Browser not loading pages",
        "Antivirus blocking legitimate software",
        "Custom application error",
        "Software license expired"
    ],
    "network": [
        "VPN connection failed",
        "WiFi not connecting",
        "Internet connection slow",
        "Cannot access network drive",
        "Firewall blocking application",
        "Network printer not found"
    ],
    "access": [
        "Password reset needed",
        "Need access to new system",
        "Permissions not working",
        "MFA setup assistance",
        "Account locked",
        "Cannot log in"
    ],
    "other": [
        "General IT question",
        "Training request",
        "Documentation needed",
        "Other technical issue"
    ]
}

# Common descriptions
DESCRIPTIONS = {
    "hardware": [
        "Device stopped working suddenly. Tried restarting but issue persists.",
        "Hardware malfunction preventing normal operation.",
        "Physical damage observed on the device.",
        "Device not responding to any input."
    ],
    "software": [
        "Application crashes when opening specific files.",
        "Error message appears: {error}",
        "Software not functioning as expected.",
        "Need assistance with software configuration."
    ],
    "network": [
        "Connection timeout errors occurring frequently.",
        "Network connectivity issues affecting productivity.",
        "Cannot reach internal resources.",
        "Slow network performance impacting work."
    ],
    "access": [
        "Unable to authenticate with current credentials.",
        "Access permissions need to be updated.",
        "Account access issues preventing work.",
        "Multi-factor authentication setup required."
    ],
    "other": [
        "General inquiry about IT services.",
        "Request for training or documentation.",
        "Other technical assistance needed."
    ]
}


def weighted_choice(choices):
    """Select a random choice based on weights."""
    items = list(choices.items())
    weights = list(choices.values())
    return random.choices(items, weights=weights)[0][0]


def generate_ticket_id(index):
    """Generate a realistic ticket ID."""
    return f"TKT-2026-{index:06d}"


def generate_employee_id():
    """Generate a realistic employee ID."""
    return f"EMP-{random.randint(10000, 99999)}"


def generate_agent_id():
    """Generate a support agent ID."""
    return f"AGENT-{random.randint(100, 999)}"


def generate_ticket():
    """Generate a single ticket."""
    # Select category and subcategory
    category = random.choice(list(CATEGORIES.keys()))
    subcategory = random.choice(CATEGORIES[category])
    
    # Select priority (weighted)
    priority = weighted_choice(PRIORITIES)
    
    # Select status (weighted)
    status = weighted_choice(STATUSES)
    
    # Generate timestamps
    created_date = fake.date_time_between(
        start_date=f"-{DAYS_BACK}d",
        end_date="now"
    )
    
    # If resolved, set resolution time
    resolution_time_minutes = None
    if status == "resolved":
        # Resolution time varies by priority
        base_time = {
            "low": 30,
            "medium": 60,
            "high": 120,
            "critical": 240
        }[priority]
        resolution_time_minutes = random.randint(
            base_time // 2,
            base_time * 2
        )
    
    # Generate employee info
    employee_id = generate_employee_id()
    department = random.choice(DEPARTMENTS)
    location = random.choice(LOCATIONS)
    
    # Generate ticket content
    subject_template = random.choice(TICKET_SUBJECTS[category])
    subject = subject_template
    
    description_template = random.choice(DESCRIPTIONS[category])
    description = description_template.format(
        error=fake.sentence()
    )
    
    # Generate tags
    tags = [category, subcategory]
    if priority == "critical":
        tags.append("urgent")
    if status == "escalated":
        tags.append("escalated")
    
    # Generate assignee info
    assignee_team = random.choice(SUPPORT_TEAMS)
    assignee_agent_id = generate_agent_id()
    
    # SLA breach (critical tickets more likely)
    sla_breach = False
    if priority == "critical" and status != "resolved":
        sla_breach = random.random() < 0.3
    
    ticket = {
        "ticket_id": generate_ticket_id(random.randint(1, 999999)),
        "created_date": created_date.isoformat(),
        "status": status,
        "priority": priority,
        "category": category,
        "subcategory": subcategory,
        "requester": {
            "employee_id": employee_id,
            "department": department,
            "location": location
        },
        "assignee": {
            "team": assignee_team,
            "agent_id": assignee_agent_id
        },
        "subject": subject,
        "description": description,
        "resolution_time_minutes": resolution_time_minutes,
        "sla_breach": sla_breach,
        "tags": tags
    }
    
    return ticket


def main():
    """Generate tickets and save to JSON file."""
    print(f"Generating {NUM_TICKETS} tickets...")
    tickets = []
    
    for i in range(NUM_TICKETS):
        if (i + 1) % 500 == 0:
            print(f"  Generated {i + 1}/{NUM_TICKETS} tickets...")
        tickets.append(generate_ticket())
    
    # Save to file
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(tickets, f, indent=2)
    
    print(f"\n✅ Generated {NUM_TICKETS} tickets")
    print(f"📁 Saved to: {OUTPUT_FILE}")
    
    # Print summary statistics
    print("\n📊 Summary Statistics:")
    print(f"  Total tickets: {len(tickets)}")
    
    status_counts = {}
    priority_counts = {}
    category_counts = {}
    
    for ticket in tickets:
        status_counts[ticket['status']] = status_counts.get(ticket['status'], 0) + 1
        priority_counts[ticket['priority']] = priority_counts.get(ticket['priority'], 0) + 1
        category_counts[ticket['category']] = category_counts.get(ticket['category'], 0) + 1
    
    print("\n  By Status:")
    for status, count in sorted(status_counts.items()):
        print(f"    {status}: {count}")
    
    print("\n  By Priority:")
    for priority, count in sorted(priority_counts.items()):
        print(f"    {priority}: {count}")
    
    print("\n  By Category:")
    for category, count in sorted(category_counts.items()):
        print(f"    {category}: {count}")


if __name__ == "__main__":
    main()
