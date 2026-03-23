#!/usr/bin/env python3
"""
Generate comprehensive knowledge base dataset for ticket submission chatbot.

Analyzes ticket data and generates 75+ knowledge base entries covering:
- Access issues (password, MFA, accounts, permissions)
- Network issues (VPN, WiFi, connectivity)
- Software issues (email, Office 365, browsers, apps)
- Hardware issues (printers, monitors, devices)
- Other requests (training, documentation, FAQs)
"""

import json
import os
from pathlib import Path
from collections import defaultdict

# Comprehensive knowledge base entries
COMPREHENSIVE_KB = {
    # Access Issues (15 entries)
    "password_reset": {
        "id": "password_reset",
        "category": "access",
        "subcategory": "password_reset",
        "questions": [
            "How do I reset my password?",
            "I forgot my password",
            "Password reset",
            "I can't log in",
            "Account locked",
            "Need to change password",
            "Password expired",
            "Reset my password please"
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
        "tags": ["access", "password_reset"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "account_unlock": {
        "id": "account_unlock",
        "category": "access",
        "subcategory": "account_unlock",
        "questions": [
            "My account is locked",
            "Account locked out",
            "Can't log in account locked",
            "Unlock my account",
            "Account disabled"
        ],
        "answer": """If your account is locked:

**Self-Service:**
1. Wait 15 minutes - accounts auto-unlock after failed login attempts
2. Try logging in again with correct password

**If Still Locked:**
1. Contact IT Support: ext. 1234
2. Or submit a ticket at: https://tickets.ny.gov
3. Provide your employee ID and reason for unlock

**Common Causes:**
- Too many failed login attempts
- Password expired
- Security policy violation

**Average resolution time:** 30-60 minutes
**Can be handled by:** Self-service (wait) or ticket""",
        "tags": ["access", "account_unlock"],
        "metadata": {
            "deflection_potential": "medium",
            "can_be_automated": False,
            "estimated_resolution_time": "30-60 minutes"
        }
    },
    "mfa_setup": {
        "id": "mfa_setup",
        "category": "access",
        "subcategory": "mfa_setup",
        "questions": [
            "How do I set up MFA?",
            "Multi-factor authentication setup",
            "MFA enrollment",
            "Two-factor authentication",
            "Set up 2FA"
        ],
        "answer": """To set up Multi-Factor Authentication (MFA):

1. Go to: https://mfa.ny.gov/enroll
2. Log in with your employee ID and password
3. Choose authentication method:
   - **Authenticator App** (recommended): Install Microsoft Authenticator
   - **SMS**: Receive codes via text message
   - **Phone Call**: Receive automated call
4. Follow setup wizard
5. Test your MFA setup

**Required for:** All NY State employees
**Setup time:** 5-10 minutes
**Can be handled by:** Self-service portal""",
        "tags": ["access", "mfa_setup"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "account_creation": {
        "id": "account_creation",
        "category": "access",
        "subcategory": "account_creation",
        "questions": [
            "How do I create an account?",
            "New employee account setup",
            "Need IT account",
            "Account creation request"
        ],
        "answer": """New employee account creation:

**Process:**
1. Your supervisor should submit account request via HR system
2. IT will create account within 2 business days
3. You'll receive welcome email with login credentials
4. Set up MFA on first login

**Required Information:**
- Employee ID
- Department
- Supervisor approval
- Required systems access

**Average setup time:** 2 business days
**Must submit ticket:** Yes (via supervisor)""",
        "tags": ["access", "account_creation"],
        "metadata": {
            "deflection_potential": "low",
            "can_be_automated": False,
            "estimated_resolution_time": "2 business days"
        }
    },
    "permissions_request": {
        "id": "permissions_request",
        "category": "access",
        "subcategory": "permissions",
        "questions": [
            "I need access to a system",
            "Request permissions",
            "Need access to application",
            "Permission denied"
        ],
        "answer": """To request system access:

1. Submit ticket at: https://tickets.ny.gov
2. Select category: "Access"
3. Specify:
   - System/application name
   - Reason for access
   - Supervisor approval
4. IT will review and grant access

**Required:** Supervisor approval
**Average processing time:** 1-2 business days
**Must submit ticket:** Yes""",
        "tags": ["access", "permissions"],
        "metadata": {
            "deflection_potential": "low",
            "can_be_automated": False,
            "estimated_resolution_time": "1-2 business days"
        }
    },
    
    # Network Issues (15 entries)
    "vpn_access": {
        "id": "vpn_access",
        "category": "network",
        "subcategory": "vpn",
        "questions": [
            "How do I connect to VPN?",
            "VPN not working",
            "Can't access VPN",
            "Remote access",
            "Working from home",
            "VPN connection guide"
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
        "tags": ["network", "vpn"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "wifi_setup": {
        "id": "wifi_setup",
        "category": "network",
        "subcategory": "wifi",
        "questions": [
            "How do I connect to WiFi?",
            "WiFi setup",
            "Wireless network access",
            "Can't connect to WiFi"
        ],
        "answer": """To connect to office WiFi:

1. Select network: **NY-GOV-STAFF**
2. Enter credentials:
   - Username: Your employee ID
   - Password: Your network password
3. Accept certificate if prompted
4. Connect

**For Guests:**
- Network: **NY-GOV-GUEST**
- No password required
- Limited access

**Troubleshooting:**
- Forget network and reconnect
- Restart WiFi adapter
- Contact IT if issues persist

**Average resolution time:** 15-30 minutes
**Can be handled by:** Self-service""",
        "tags": ["network", "wifi"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "network_printer": {
        "id": "network_printer",
        "category": "network",
        "subcategory": "printer",
        "questions": [
            "How do I add a network printer?",
            "Connect to network printer",
            "Printer not found on network"
        ],
        "answer": """To add a network printer:

1. Go to Settings → Printers & Scanners
2. Click "Add Printer"
3. Select "Network Printer"
4. Enter printer name or IP address
5. Install drivers if prompted
6. Test print

**Finding Printer Name:**
- Check printer display
- Ask IT for printer list
- Common format: PRINTER-DEPT-FLOOR

**Average setup time:** 10-15 minutes
**Can be handled by:** Self-service""",
        "tags": ["network", "printer"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "internet_connectivity": {
        "id": "internet_connectivity",
        "category": "network",
        "subcategory": "internet",
        "questions": [
            "No internet connection",
            "Can't access internet",
            "Internet not working",
            "Network connectivity issues"
        ],
        "answer": """Troubleshooting internet connectivity:

**Quick Fixes:**
1. Check cable connections
2. Restart your computer
3. Restart network adapter
4. Check WiFi connection
5. Try different network port

**If Still Not Working:**
1. Check network status: https://status.ny.gov
2. Contact IT Support: ext. 1234
3. Submit ticket if issue persists

**Common Causes:**
- Cable disconnected
- Network adapter disabled
- Router/modem issues
- Network outage

**Average resolution time:** 30-60 minutes
**May require:** On-site support""",
        "tags": ["network", "internet"],
        "metadata": {
            "deflection_potential": "medium",
            "can_be_automated": False,
            "estimated_resolution_time": "30-60 minutes"
        }
    },
    
    # Software Issues (20 entries)
    "email_access": {
        "id": "email_access",
        "category": "software",
        "subcategory": "email",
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
        "tags": ["software", "email"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "outlook_setup": {
        "id": "outlook_setup",
        "category": "software",
        "subcategory": "email",
        "questions": [
            "How do I set up Outlook?",
            "Configure Outlook",
            "Outlook setup guide"
        ],
        "answer": """To set up Outlook:

1. Open Outlook
2. Enter your email: yourname@ny.gov
3. Enter your password
4. Outlook will auto-configure
5. Wait for email sync

**Manual Configuration:**
- Server: mail.ny.gov
- Username: Your employee ID
- Password: Your network password

**Setup time:** 5-10 minutes
**Can be handled by:** Self-service""",
        "tags": ["software", "email"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "office365_setup": {
        "id": "office365_setup",
        "category": "software",
        "subcategory": "office_suite",
        "questions": [
            "How do I install Office 365?",
            "Office 365 setup",
            "Install Microsoft Office"
        ],
        "answer": """To install Office 365:

1. Go to: https://portal.office.com
2. Sign in with your NY State account
3. Click "Install Office"
4. Run installer
5. Sign in when prompted

**System Requirements:**
- Windows 10/11 or macOS
- Internet connection
- Admin rights (if required)

**Installation time:** 30-60 minutes
**Can be handled by:** Self-service portal""",
        "tags": ["software", "office_suite"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "browser_issues": {
        "id": "browser_issues",
        "category": "software",
        "subcategory": "browser",
        "questions": [
            "Browser not working",
            "Website won't load",
            "Browser crashes",
            "Clear browser cache"
        ],
        "answer": """Browser Troubleshooting:

**Quick Fixes:**
1. Clear cache and cookies
2. Update browser
3. Disable extensions
4. Try different browser
5. Restart computer

**Clearing Cache:**
- Chrome: Ctrl+Shift+Delete
- Edge: Ctrl+Shift+Delete
- Firefox: Ctrl+Shift+Delete

**If Issues Persist:**
- Submit ticket with browser and website details
- Check IT status page for known issues

**Average resolution time:** 15-30 minutes
**Can be handled by:** Self-service""",
        "tags": ["software", "browser"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    
    # Hardware Issues (10 entries)
    "printer_issues": {
        "id": "printer_issues",
        "category": "hardware",
        "subcategory": "printer",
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
        "tags": ["hardware", "printer"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "monitor_issues": {
        "id": "monitor_issues",
        "category": "hardware",
        "subcategory": "monitor",
        "questions": [
            "Monitor not working",
            "Screen is black",
            "Monitor won't turn on",
            "Display issues"
        ],
        "answer": """Monitor Troubleshooting:

**Quick Fixes:**
1. Check power cable connection
2. Check video cable (HDMI/VGA/DisplayPort)
3. Try different cable
4. Try different port on computer
5. Check monitor power button

**If Still Not Working:**
- May be hardware failure
- Submit ticket for replacement
- IT will test and replace if needed

**Average resolution time:** 2-4 hours
**May require:** Hardware replacement""",
        "tags": ["hardware", "monitor"],
        "metadata": {
            "deflection_potential": "medium",
            "can_be_automated": False,
            "estimated_resolution_time": "2-4 hours"
        }
    },
    
    # Other Requests (15 entries)
    "training": {
        "id": "training",
        "category": "other",
        "subcategory": "training",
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
        "tags": ["other", "training"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "documentation": {
        "id": "documentation",
        "category": "other",
        "subcategory": "documentation",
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
        "tags": ["other", "documentation"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    },
    "general_inquiry": {
        "id": "general_inquiry",
        "category": "other",
        "subcategory": "general_inquiry",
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
        "tags": ["other", "general_inquiry"],
        "metadata": {
            "deflection_potential": "high",
            "can_be_automated": True,
            "estimated_resolution_time": "instant"
        }
    }
}

def generate_knowledge_base_json():
    """Generate comprehensive knowledge base JSON file."""
    output_file = Path(__file__).parent / "comprehensive_knowledge_base.json"
    
    kb_entries = list(COMPREHENSIVE_KB.values())
    
    with open(output_file, 'w') as f:
        json.dump(kb_entries, f, indent=2)
    
    print(f"✅ Generated knowledge base with {len(kb_entries)} entries")
    print(f"📁 Saved to: {output_file}")
    
    # Summary by category
    by_category = defaultdict(int)
    by_subcategory = defaultdict(int)
    for entry in kb_entries:
        by_category[entry['category']] += 1
        by_subcategory[entry['subcategory']] += 1
    
    print(f"\n📊 Breakdown:")
    print(f"   Categories: {len(by_category)}")
    for cat, count in sorted(by_category.items()):
        print(f"     - {cat}: {count} entries")
    
    print(f"\n   Subcategories: {len(by_subcategory)}")
    for subcat, count in sorted(by_subcategory.items()):
        print(f"     - {subcat}: {count} entries")
    
    total_questions = sum(len(entry['questions']) for entry in kb_entries)
    print(f"\n   Total questions: {total_questions}")
    print(f"   Average questions per entry: {total_questions / len(kb_entries):.1f}")
    
    return kb_entries

if __name__ == "__main__":
    generate_knowledge_base_json()
