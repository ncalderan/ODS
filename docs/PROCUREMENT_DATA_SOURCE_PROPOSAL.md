# NY Procurement & Contracting Data Source - ODS Demo Proposal

**Source:** [OSC Procurement and Contracting](https://www.osc.ny.gov/state-agencies/contracts)  
**Date:** February 26, 2026

---

## Executive Summary

The [Office of the New York State Comptroller (OSC)](https://www.osc.ny.gov/state-agencies/contracts) publishes extensive procurement and contracting data. We can add this as a **second data source** to the ODS demo, enabling:

1. **Contract data search** – Active contracts, vendors, amounts, agencies
2. **Policy & process search** – How to contract in NY, bid protests, vendor requirements
3. **Cross-source analytics** – Link contracts to agencies that also generate tickets

---

## What OSC Provides (Public Data)

### 1. Contract Data (Downloadable)

| Dataset | Format | Description | URL |
|---------|--------|-------------|-----|
| **Active Agency Contracts** | Excel, PDF | Contracts in effect during report period | [psa-active-contracts-2024.xlsx](https://www.osc.ny.gov/files/state-agencies/contracts/2024/excel/psa-active-contracts-2024.xlsx) |
| **OSC Reviewed Contracts** | Excel, PDF | Contracts approved by Comptroller | [psa-osc-contracts-2024.xlsx](https://www.osc.ny.gov/files/state-agencies/contracts/2024/excel/psa-osc-contracts-2024.pdf) |
| **Centralized Contracts** | Excel, PDF | Agency purchases from centralized contracts | [psa-centralized-contracts-2024.xlsx](https://www.osc.ny.gov/files/state-agencies/contracts/2024/excel/psa-centralized-contracts-2024.xlsx) |

### 2. Searchable Systems

| Resource | Records | Description |
|----------|---------|-------------|
| **State Contracts Search** | 260,000+ | Search contracts in effect since April 1, 2012 | [Contract Search](http://wwe2.osc.state.ny.us/transparency/contracts/contractsearch.cfm) |
| **State Contracts by the Numbers** | Dashboard | Breakdown by agency/authority or type | [By the Numbers](https://www.osc.ny.gov/state-agencies/contracts/by-the-numbers) |
| **Open Book New York** | Multiple | State payments, spending, local gov data | [Open Book NY](https://www.osc.ny.gov/open-book-new-york) |

### 3. Policy & Process Documentation

| Topic | Resources |
|-------|-----------|
| **Vendor Responsibility** | [Questionnaire](https://www.osc.ny.gov/state-vendors/vendrep/file-your-vendor-responsibility-questionnaire), [Documentation Requirements](https://www.osc.ny.gov/state-vendors/vendrep/vendor-responsibility-documentation), [Research Vendors](https://www.osc.ny.gov/state-vendors/vendrep/research-vendor-information) |
| **Bid Protests** | [How to Protest](https://www.osc.ny.gov/state-agencies/gfo/chapter-xi/xi17-protest-procedures), [Search Bid Protest Decisions](https://onlineservices.osc.state.ny.us/bocbp) |
| **Comptroller Oversight** | [Oversight Report](https://www.osc.ny.gov/state-agencies/contracts/oversight) |
| **Prompt Contracting** | [NFP Contracting Report](https://www.osc.ny.gov/files/state-agencies/contracts/2024/pdf/prompt-contracting-report-2024.pdf) |

---

## Proposed ODS Implementation

### Option A: Synthetic Data (Recommended for Demo)

Generate realistic contract data following OSC patterns. **Pros:** Full control, no licensing, repeatable. **Cons:** Not real data.

### Option B: Ingest Real Data

Download and parse the PSA Excel files. **Pros:** Real data. **Cons:** Schema may change, licensing/terms of use to verify, one-time snapshot.

### Option C: Hybrid

- **Contracts index:** Synthetic data (or parsed Excel if we add a loader)
- **Knowledge base:** Real policy content (how to bid, vendor requirements, protest procedures)

---

## Proposed Data Structures

### 1. Contracts Index (`ods-contracts`)

**Based on [PSA Active Contracts Excel](https://www.osc.ny.gov/files/state-agencies/contracts/2024/excel/psa-active-contracts-2024.xlsx) columns:**

| PSA Column | Our Field | Type |
|------------|-----------|------|
| CONTRACT NUMBER | contract_number | keyword |
| VENDOR NAME | vendor_name | keyword |
| VENDOR ADDRESS | vendor_address | text |
| CONTRACTING DEPARTMENT NAME | agency | keyword |
| CONTRACTING BUSINESS UNIT NAME | business_unit | keyword |
| CONTRACT DESCRIPTION | description | text |
| CONTRACT AMOUNT | contract_amount | float |
| LIFE-TO-DATE EXPENDITURES | expenditures_to_date | float |
| CONTRACT START DATE | start_date | date |
| CONTRACT END DATE | end_date | date |
| APPROVAL DATE | approval_date | date |
| APPROVER | approver | keyword (agency/OSC) |
| CONTRACT CATEGORY | contract_category | keyword |
| METHOD OF AWARD | method_of_award | keyword |
| NUMBER OF BIDS | number_of_bids | integer |

**Sample document:**

```json
{
  "contract_id": "C-2024-001234",
  "contract_number": "C12345678",
  "vendor_name": "Acme Technology Solutions LLC",
  "vendor_address": "123 Main St, Albany, NY 12207",
  "agency": "Office of Information Technology Services",
  "business_unit": "Enterprise Technology",
  "description": "IT consulting services for enterprise system modernization",
  "contract_amount": 1250000.00,
  "expenditures_to_date": 450000.00,
  "start_date": "2024-04-01",
  "end_date": "2027-03-31",
  "approval_date": "2024-03-15",
  "approver": "OSC",
  "contract_category": "Consultant",
  "method_of_award": "Competitive",
  "number_of_bids": 5,
  "status": "active",
  "created_date": "2024-03-15T10:00:00Z"
}
```

### 2. Procurement Knowledge Base (`ods-procurement-kb`)

Policy and process content for search:

| Category | Subcategory | Example Questions |
|----------|-------------|-------------------|
| **vendor** | registration | How do I register as a state vendor? |
| **vendor** | responsibility | What documentation do I need for vendor responsibility? |
| **bidding** | process | How do I bid on a state contract? |
| **bidding** | thresholds | What are the procurement thresholds? |
| **protest** | procedure | How do I protest a contract award? |
| **protest** | decisions | Where can I search bid protest decisions? |
| **mwbe** | requirements | What are MWBE requirements for state contracts? |
| **contract** | oversight | What is the Comptroller's role in contract oversight? |

---

## Demo Scenarios

### Contract Data Queries (Agent Builder)

- "What active contracts does ITS have?"
- "Which vendors have the largest contracts with NY State?"
- "Show me contracts expiring in the next 90 days"
- "What's the total contract value by agency?"
- "Which contracts have MWBE participation?"

### Policy Search (Knowledge Base Chatbot)

- "How do I register as a state vendor?"
- "What are the bid protest procedures?"
- "What documentation do I need for vendor responsibility?"
- "What are the procurement thresholds for competitive bidding?"

### Cross-Source Analytics

- "Which agencies have the most tickets AND the most contracts?" (tickets + contracts)
- "Show contract spend by agency alongside ticket volume" (correlation)

---

## Implementation Plan

### Phase 1: Data Generation

1. **`generate_contracts.py`** – Synthetic contract data (2,000–5,000 records)
   - NY State agencies (match ticket departments)
   - Realistic vendor names (Faker)
   - Contract types, amounts, dates
   - MWBE flags

2. **`generate_procurement_kb.py`** – Knowledge base entries
   - Vendor registration process
   - Bid protest procedures
   - Vendor responsibility requirements
   - Procurement thresholds
   - MWBE requirements
   - Links to OSC resources

### Phase 2: Ingestion

1. **`ingest_contracts.py`** – Load into `ods-contracts`
2. **`ingest_procurement_kb.py`** – Load into `ods-procurement-kb` (or extend `ods-knowledge-base` with category)

### Phase 3: Kibana & Agent Builder

1. **Data view** – `ods-contracts`
2. **Dashboard** – Contract analytics (by agency, vendor, type, MWBE)
3. **Agent tools** – ES|QL for contracts (by agency, vendor, amount, status)
4. **Knowledge base** – Procurement policy search (or extend ticket submission agent)

### Phase 4: Presentation

1. Add procurement scene to ODS demo presentation
2. Demo scenarios: contract search + policy search

---

## Real Data: What We Can Get

| Source | Accessibility | Use Case |
|--------|---------------|---------|
| **PSA Active Contracts Excel** | Direct download | Parse columns, ingest into `ods-contracts` |
| **Contract Search (wwe2.osc)** | Web UI only | No public API; would need scraping (not recommended) |
| **Open Book NY** | Search UI | No bulk API; Excel downloads for some reports |
| **Policy pages** | Public HTML | Extract text for knowledge base |

**Recommendation:** Use **synthetic contract data** for demo repeatability. Use **real policy content** (manually curated) for the procurement knowledge base to ensure accuracy.

---

## Next Steps

1. **Confirm approach** – Synthetic vs. real contract data
2. **Create `generate_contracts.py`** – Match PSA report structure
3. **Create procurement KB** – 15–20 policy entries
4. **Add ingestion scripts** – `ingest_contracts.py`, `ingest_procurement_kb.py`
5. **Create Kibana data view + dashboard** – Contract analytics
6. **Add Agent Builder tools** – Contract queries + procurement KB search
7. **Update presentation** – Procurement demo scene

---

## References

- [OSC Procurement and Contracting](https://www.osc.ny.gov/state-agencies/contracts)
- [Open Book New York](https://www.osc.ny.gov/open-book-new-york)
- [State Contracts by the Numbers](https://www.osc.ny.gov/state-agencies/contracts/by-the-numbers)
- [PSA Report 2024 – Active Contracts (Excel)](https://www.osc.ny.gov/files/state-agencies/contracts/2024/excel/psa-active-contracts-2024.xlsx)
