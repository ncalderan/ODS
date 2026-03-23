# ODS Demo Project - Conversation Log

## Initial Discussion - February 26, 2026

### Project Overview
Building an Operational Data Store (ODS) demo for the State of New York. The demo will showcase Elasticsearch as a unified data store with agentic AI capabilities (Agent Builder) for analytics and natural language querying.

### Demo Structure

**Facet 1: Presentation**
- Using `presentation-app-main.zip` (React-based interactive presentation tool)
- Quick slideshow format
- Can embed live demo links or screenshots

**Facet 2: Live Elastic ODS Demo**
- Operating within Elasticsearch
- Two data sources:
  1. **Ticketing System** ✅ (Confirmed)
     - Analytics: Tickets submitted last week, common questions, data availability checks
     - Agentic chatbot integration for answering user queries
     - True analytics on operational data
  
  2. **Data Source 2** 🎯 (To be determined)
     - Options discussed: Salesforce HR, Employee Records, DMV data
     - User requested suggestions before implementation

### Key Requirements
- Ingest wide variety of data into Elasticsearch
- Provide analytics and views via agentic AI
- Demonstrate operational insights
- Show data availability for chatbot responses
- Cross-source analytics capabilities

### Recommendations Provided
See `DEMO_PROPOSAL.md` for detailed recommendations.

**Primary Recommendation:** Employee/HR Records as Data Source 2
- Strong correlation opportunities with ticketing system
- Rich analytics potential
- Government-relevant use cases
- Perfect for Agent Builder natural language queries

### Next Steps
1. Review proposal document
2. Confirm Data Source 2 selection
3. Begin data generation and ingestion setup
4. Configure Agent Builder
5. Build dashboards and test scenarios

---

## Notes
- Presentation app is a React/Vite application with 17+ interactive scenes
- Current workspace has Elasticsearch connection configured
- Focus on demonstrating ODS value: unified view, cross-source analytics, AI-powered insights

---

## Architecture Decision - February 26, 2026

### Frontend Approach Decision

**Decision:** Build within Kibana/Agent Builder (not custom frontend)

**Rationale:**
- ✅ **Repeatability**: Kibana-as-code for version-controlled configs
- ✅ **Team Collaboration**: Standard Elastic tools everyone knows
- ✅ **Maintenance**: Less custom code to maintain
- ✅ **Documentation**: Self-documenting configs + setup guides

### Implementation Started

**Ticketing System Dataset** ✅ (In Progress)
- Created repeatable project structure
- Built data generation script (`generate_tickets.py`)
- Built ingestion script (`ingest_tickets.py`)
- Created Kibana dashboard config (Kibana-as-code format)
- Created comprehensive setup documentation
- Created automated setup script

**Project Structure Created:**
```
ODS/
├── docs/                    # Documentation
├── data-generation/         # Data generation scripts
├── ingestion/              # Ingestion scripts
├── kibana-configs/          # Kibana-as-code configs
├── agent-builder/          # Agent Builder configs (coming)
├── scripts/                # Utility scripts
└── presentation-app/        # Existing presentation
```

**Files Created:**
- `ARCHITECTURE.md` - Architecture decisions and structure
- `README.md` - Project overview and quick start
- `docs/TICKETING_SETUP.md` - Complete setup guide
- `data-generation/generate_tickets.py` - Ticket data generator
- `ingestion/python/ingest_tickets.py` - Elasticsearch ingestion
- `kibana-configs/dashboards/tickets-analytics.json` - Dashboard config
- `scripts/setup-tickets.sh` - Automated setup script

**Next Steps:**
1. Test ticketing dataset setup end-to-end
2. Gather feedback on structure and approach
3. Proceed with Employee/HR dataset (Data Source 2)

---

**Status:** Ticketing dataset structure complete, ready for testing
