#!/usr/bin/env python3
"""
Generate knowledge base content for ticket submission chatbot.

This script extracts common questions and answers from ticket data
to create a knowledge base that helps users before submitting tickets.
"""

import json
import os
from pathlib import Path
from collections import defaultdict

# Common Q&A pairs based on ticket categories
KNOWLEDGE_BASE_CONTENT = {
    "password_reset": {
        "questions": [
            "How do I reset my password?",
            "I forgot my password",
            "Password reset",
            "I can't log in",
            "Account locked"
        ],
        "answer": """To reset your New York State password:

1. Go to the New York State password reset portal: https://password.ny.gov/reset
2. Enter your New York State employee ID or email address (ending in @ny.gov)
3. Follow the verification steps (email or phone)
4. Create a new password following New York State requirements:
   - At least 12 characters
   - Mix of uppercase, lowercase, numbers, and special characters
   - Cannot be a previous password

If you're locked out of your New York State account, contact New York State IT Support at ext. 1234 or submit a ticket.

**Average resolution time:** 15-30 minutes
**Can be handled by:** Self-service portal or chatbot""",
        "category": "access",
        "subcategory": "password_reset"
    },
    "vpn_access": {
        "questions": [
            "How do I connect to VPN?",
            "VPN not working",
            "Can't access VPN",
            "Remote access",
            "Working from home"
        ],
        "answer": """To connect to VPN:

1. Install the VPN client from the IT portal
2. Launch the VPN application
3. Enter your credentials:
   - Username: Your employee ID
   - Password: Your network password
4. Select your connection profile (Standard or Secure)
5. Click Connect

**Troubleshooting:**
- Ensure you're connected to internet
- Check firewall settings
- Verify your account is active
- Try disconnecting and reconnecting

**Average resolution time:** 30-60 minutes
**Common issues:** Expired credentials, firewall blocking, network issues""",
        "category": "network",
        "subcategory": "vpn"
    },
    "email_access": {
        "questions": [
            "Email not working",
            "Can't access email",
            "Email login issues",
            "Outlook not connecting",
            "Email password"
        ],
        "answer": """Email Access Issues:

**For Outlook:**
1. Check your internet connection
2. Verify your email credentials
3. Try restarting Outlook
4. Check if email works in web browser: https://mail.ny.gov

**For Web Access:**
- URL: https://mail.ny.gov
- Username: Your employee ID
- Password: Your network password

**Common Issues:**
- Expired password → Reset password
- Account locked → Contact IT Support
- Server issues → Check IT status page

**Average resolution time:** 1-2 hours
**Self-service:** Password reset can be done via portal""",
        "category": "software",
        "subcategory": "email"
    },
    "printer_issues": {
        "questions": [
            "Printer not working",
            "Can't print",
            "Printer offline",
            "How to add printer",
            "Printer setup"
        ],
        "answer": """Printer Troubleshooting:

**Quick Fixes:**
1. Check printer is powered on and online
2. Verify network connection (for network printers)
3. Check for paper jams or low toner
4. Restart the print spooler service
5. Remove and re-add printer

**Adding a Network Printer:**
1. Go to Settings → Printers & Scanners
2. Click "Add Printer"
3. Select "Network Printer"
4. Enter printer name or IP address
5. Install drivers if prompted

**Common Issues:**
- Printer offline → Check power and network
- Driver issues → Reinstall printer drivers
- Paper jams → Clear paper path

**Average resolution time:** 1-3 hours
**May require:** On-site support for hardware issues""",
        "category": "hardware",
        "subcategory": "printer"
    },
    "training": {
        "questions": [
            "How do I get training?",
            "Training registration",
            "IT training courses",
            "How to use software",
            "Training schedule"
        ],
        "answer": """IT Training Resources:

**Available Training:**
- New Employee Orientation (monthly)
- Office 365 Basics (weekly)
- Security Awareness (quarterly)
- Software-specific training (on-demand)

**How to Register:**
1. Visit: https://training.ny.gov/it
2. Browse available courses
3. Click "Register" for desired session
4. You'll receive calendar invite

**Self-Service Resources:**
- Knowledge Base: https://kb.ny.gov
- Video Tutorials: https://training.ny.gov/videos
- User Guides: Available in IT portal

**For Custom Training:**
Submit a ticket with "Training Request" category

**Average response time:** 1-2 business days
**Can be handled by:** Self-service portal or chatbot""",
        "category": "other",
        "subcategory": "training"
    },
    "documentation": {
        "questions": [
            "Where can I find documentation?",
            "User guide",
            "How-to documentation",
            "IT procedures",
            "Policy documents"
        ],
        "answer": """Documentation Resources:

**Knowledge Base:**
- URL: https://kb.ny.gov
- Searchable articles and guides
- Common procedures and FAQs

**User Guides:**
- Available in IT Portal under "Documentation"
- Software-specific guides
- Process documentation

**Policy Documents:**
- IT Policies: https://it.ny.gov/policies
- Security Policies: https://security.ny.gov/policies
- Acceptable Use Policy: Available in employee handbook

**Requesting Documentation:**
Submit a ticket with "Documentation Request" category

**Average response time:** 1-2 business days
**Can be handled by:** Self-service portal or chatbot""",
        "category": "other",
        "subcategory": "documentation"
    },
    "general_inquiry": {
        "questions": [
            "IT service desk hours",
            "How to submit a ticket",
            "IT support contact",
            "What is IT support",
            "IT services available"
        ],
        "answer": """IT Service Desk Information:

**Hours:**
- Monday-Friday: 7:00 AM - 6:00 PM
- After-hours: Emergency support only
- Holidays: Limited support

**How to Submit a Ticket:**
1. Go to: https://tickets.ny.gov
2. Click "Submit Ticket"
3. Fill out the form:
   - Category (hardware, software, network, access, other)
   - Description of issue
   - Priority level
4. Submit

**Contact:**
- Phone: (518) 555-1234
- Email: itsupport@ny.gov
- Portal: https://tickets.ny.gov

**Services:**
- Hardware support
- Software installation
- Network access
- Account management
- Training and documentation

**Can be handled by:** Chatbot or self-service portal""",
        "category": "other",
        "subcategory": "general_inquiry"
    }
}

def generate_knowledge_base_json():
    """Generate knowledge base JSON file."""
    output_file = Path(__file__).parent / "knowledge_base.json"
    
    kb_entries = []
    for kb_id, content in KNOWLEDGE_BASE_CONTENT.items():
        entry = {
            "id": kb_id,
            "category": content["category"],
            "subcategory": content["subcategory"],
            "questions": content["questions"],
            "answer": content["answer"],
            "tags": [content["category"], content["subcategory"]],
            "metadata": {
                "deflection_potential": "high",
                "can_be_automated": True,
                "estimated_resolution_time": "instant"
            }
        }
        kb_entries.append(entry)
    
    with open(output_file, 'w') as f:
        json.dump(kb_entries, f, indent=2)
    
    print(f"✅ Generated knowledge base with {len(kb_entries)} entries")
    print(f"📁 Saved to: {output_file}")
    
    return kb_entries

if __name__ == "__main__":
    generate_knowledge_base_json()
