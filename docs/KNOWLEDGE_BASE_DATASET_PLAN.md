# Knowledge Base Dataset Generation Plan

## Current State

We have:
- ✅ 7 knowledge base entries (password reset, VPN, email, printer, training, documentation, general inquiry)
- ✅ 35 documents in `ods-knowledge-base` index (one per question variant)
- ✅ Ticket data (50,000+ tickets) with categories and subcategories

## Goal

Generate a comprehensive knowledge base dataset that:
1. **Covers common IT questions** that can be answered without human intervention
2. **Reduces low-priority ticket pressure** by providing instant answers
3. **Includes step-by-step instructions** for self-service
4. **Covers all ticket categories** (hardware, software, network, access, other)

## Proposed Dataset Structure

### Categories to Expand

1. **Access Issues** (Expand from 1 to 10+ entries)
   - Password reset (existing)
   - Account unlock
   - MFA setup
   - Account creation
   - Permission requests
   - Password policy questions
   - Account deletion
   - Access to specific systems
   - SSO login issues
   - Account recovery

2. **Network Issues** (Expand from 1 to 10+ entries)
   - VPN connection (existing)
   - WiFi setup
   - Network printer
   - Internet connectivity
   - Firewall issues
   - Network drive access
   - Remote access
   - Network troubleshooting
   - DNS issues
   - Port access requests

3. **Software Issues** (Expand from 1 to 15+ entries)
   - Email access (existing)
   - Outlook configuration
   - Office 365 setup
   - Browser issues
   - Application installation
   - Software updates
   - License activation
   - Custom application help
   - Antivirus issues
   - Email forwarding rules
   - Calendar sync
   - Teams setup
   - OneDrive sync
   - Software compatibility
   - Application crashes

4. **Hardware Issues** (Expand from 1 to 10+ entries)
   - Printer problems (existing)
   - Monitor issues
   - Keyboard/mouse
   - Desktop equipment
   - Laptop issues
   - Phone setup
   - Peripheral devices
   - Hardware replacement requests
   - Device setup
   - Hardware troubleshooting

5. **Other Requests** (Expand from 3 to 15+ entries)
   - Training (existing)
   - Documentation (existing)
   - General inquiry (existing)
   - Service desk hours
   - How to submit tickets
   - IT policies
   - Service catalog
   - FAQ answers
   - System status
   - Maintenance schedules
   - Software requests
   - Equipment requests
   - Access requests
   - Service information
   - Contact information

## Dataset Generation Approach

### Option A: Generate from Ticket Data (Recommended)

**Process:**
1. Analyze existing ticket data
2. Extract common questions from ticket subjects/descriptions
3. Generate Q&A pairs based on resolved tickets
4. Create step-by-step answers from ticket resolutions
5. Add self-service links and resources

**Pros:**
- Based on real data
- Reflects actual user questions
- Uses actual resolution steps

**Cons:**
- May need manual review
- Some tickets may not have good answers

### Option B: Template-Based Generation

**Process:**
1. Create templates for each category
2. Generate variations of common questions
3. Create standardized answers
4. Add category-specific details

**Pros:**
- Consistent format
- Comprehensive coverage
- Easy to generate many entries

**Cons:**
- Less personalized
- May not match actual user language

### Option C: Hybrid Approach (Recommended)

**Process:**
1. Analyze ticket data to identify common questions
2. Create templates based on real patterns
3. Generate variations
4. Review and refine

## Proposed Dataset Size

### Target Numbers

- **Total Knowledge Base Entries:** 50-100 entries
- **Questions per Entry:** 5-10 variations
- **Total Documents:** 250-500 documents in index

### Breakdown by Category

- Access: 10-15 entries
- Network: 10-15 entries
- Software: 15-20 entries
- Hardware: 10-15 entries
- Other: 15-20 entries

## Data Generation Script

### Script: `generate_comprehensive_kb.py`

**Features:**
1. Analyze ticket data for patterns
2. Generate Q&A pairs
3. Create multiple question variations
4. Add metadata (category, deflection potential, etc.)
5. Export to JSON format
6. Ready for ingestion

### Output Format

```json
{
  "id": "password_reset_v2",
  "category": "access",
  "subcategory": "password_reset",
  "questions": [
    "How do I reset my password?",
    "I forgot my password",
    "Password reset",
    "I can't log in",
    "Account locked",
    "Need to change password",
    "Password expired"
  ],
  "answer": "Step-by-step instructions...",
  "self_service_links": [
    "https://password.ny.gov/reset"
  ],
  "metadata": {
    "deflection_potential": "high",
    "can_be_automated": true,
    "estimated_resolution_time": "instant",
    "ticket_count": 2230,
    "avg_resolution_time_minutes": 25
  }
}
```

## Questions to Answer

1. **Dataset Size:** How many entries do you want? (50-100 recommended)
2. **Source:** Generate from ticket data, templates, or both?
3. **Coverage:** Focus on high-volume categories or comprehensive coverage?
4. **Quality:** Auto-generate or manual review required?
5. **Updates:** Should script be rerunnable to update KB?

## Implementation Steps

1. ✅ Analyze ticket data for common questions
2. ⏭️ Create generation script
3. ⏭️ Generate knowledge base entries
4. ⏭️ Review and refine
5. ⏭️ Ingest into Elasticsearch
6. ⏭️ Update Agent Builder knowledge base
7. ⏭️ Test chatbot responses
