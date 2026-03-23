# ODS Demo Architecture - Repeatable Setup

## Overview

This demo uses **Kibana-as-code** and **Agent Builder** for maximum repeatability and team collaboration. All configurations are version-controlled and can be easily replicated across environments.

## Architecture Decision: Kibana/Agent Builder vs Custom Frontend

**Decision: Build within Kibana/Agent Builder**

### Rationale

1. **Repeatability** ✅
   - Kibana Saved Objects export as JSON
   - Agent Builder configs are exportable
   - Version control friendly
   - One-command import/export

2. **Team Collaboration** ✅
   - No custom deployment needed
   - Standard Elastic tools everyone knows
   - Easy to share and replicate

3. **Maintenance** ✅
   - Less custom code to maintain
   - Updates come from Elastic
   - Built-in features (visualizations, filters, etc.)

4. **Documentation** ✅
   - Configs are self-documenting
   - Can add READMEs for setup steps
   - Kibana-as-code makes diffs easy

## Project Structure

```
ODS/
├── docs/                          # Documentation
│   ├── SETUP.md                  # Setup instructions
│   ├── DEMO_SCENARIOS.md         # Demo flow and scenarios
│   └── DATA_GENERATION.md        # Data generation guide
│
├── kibana-configs/               # Kibana-as-code configurations
│   ├── dashboards/              # Dashboard definitions (JSON)
│   │   ├── ods-overview.json
│   │   ├── tickets-analytics.json
│   │   └── hr-analytics.json
│   ├── lens/                    # Lens visualization definitions
│   │   ├── ticket-metrics.json
│   │   └── employee-distribution.json
│   └── data-views/              # Data view configurations
│       ├── ods-tickets.json
│       └── ods-employees.json
│
├── agent-builder/               # Agent Builder configurations
│   ├── agent-config.json       # Main agent configuration
│   ├── knowledge-base.json      # Knowledge base setup
│   └── system-prompts.md        # System prompts and instructions
│
├── data-generation/             # Data generation scripts
│   ├── generate_tickets.py     # Generate ticket data
│   ├── generate_employees.py   # Generate employee data
│   └── requirements.txt        # Python dependencies
│
├── ingestion/                   # Data ingestion scripts/configs
│   ├── elastic-agent/          # Elastic Agent configs
│   ├── logstash/               # Logstash pipelines (if needed)
│   └── python/                 # Python ingestion scripts
│
├── scripts/                     # Utility scripts
│   ├── setup.sh                # One-command setup
│   ├── export-kibana.sh        # Export Kibana configs
│   └── import-kibana.sh        # Import Kibana configs
│
└── presentation-app/           # Presentation slides (existing)
    └── presentation-app-main/
```

## Components

### 1. Kibana Dashboards (Kibana-as-code)

**Location:** `kibana-configs/dashboards/`

- **ods-overview.json**: Main ODS dashboard with KPIs
- **tickets-analytics.json**: IT ticketing system analytics
- **hr-analytics.json**: Employee/HR analytics
- **cross-source-analytics.json**: Correlated analytics across both sources

**Benefits:**
- Version controlled as JSON
- Easy to diff and review
- One-command import/export
- Portable across clusters

### 2. Agent Builder Configuration

**Location:** `agent-builder/`

- **agent-config.json**: Agent configuration (knowledge base, tools, etc.)
- **system-prompts.md**: System prompts for natural language queries
- **knowledge-base.json**: Index mappings and search configs

**Benefits:**
- Exportable configuration
- Version controlled
- Easy to replicate
- Self-documenting

### 3. Data Generation Scripts

**Location:** `data-generation/`

- Python scripts using Faker for realistic data
- Ensures correlation between data sources (same employee IDs)
- Configurable volume and date ranges

### 4. Ingestion Pipelines

**Location:** `ingestion/`

- Elastic Agent configs for production-like ingestion
- Python scripts for demo data loading
- Logstash pipelines (if needed)

## Setup Workflow

### For New Team Members

1. **Clone Repository**
   ```bash
   git clone <repo>
   cd ODS
   ```

2. **Set Up Elasticsearch Connection**
   ```bash
   export KIBANA_URL="https://your-kibana:5601"
   export KIBANA_USERNAME="elastic"
   export KIBANA_PASSWORD="changeme"
   ```

3. **Generate Demo Data**
   ```bash
   cd data-generation
   pip install -r requirements.txt
   python generate_tickets.py
   python generate_employees.py
   ```

4. **Ingest Data**
   ```bash
   cd ../ingestion/python
   python ingest_tickets.py
   python ingest_employees.py
   ```

5. **Import Kibana Configs**
   ```bash
   cd ../../scripts
   ./import-kibana.sh
   ```

6. **Configure Agent Builder**
   - Import `agent-builder/agent-config.json` via Kibana UI
   - Or use API if available

### For Demo Presenters

1. **Run Setup Script**
   ```bash
   ./scripts/setup.sh
   ```
   This will:
   - Check Elasticsearch connection
   - Generate fresh demo data
   - Ingest data
   - Import Kibana dashboards
   - Verify Agent Builder config

2. **Open Kibana**
   - Navigate to Dashboards
   - Open "ODS Overview" dashboard
   - Test Agent Builder chat

## Repeatability Features

### Version Control
- All configs in Git
- Easy to track changes
- Rollback capability
- Branch for different demo scenarios

### Export/Import Scripts
- `export-kibana.sh`: Export current Kibana configs
- `import-kibana.sh`: Import configs from repo
- Automated validation

### Documentation
- Setup guides for each component
- Demo scenarios documented
- Troubleshooting guides
- Architecture decisions documented

## Presentation Integration

The existing `presentation-app` can:
- Link to Kibana dashboards (embedded iframe or direct links)
- Show screenshots of Agent Builder interactions
- Transition from slides to live demo seamlessly

## Benefits Summary

✅ **Repeatable**: One-command setup for new environments  
✅ **Version Controlled**: All configs in Git  
✅ **Team Friendly**: Standard Elastic tools  
✅ **Maintainable**: Less custom code  
✅ **Documented**: Self-documenting configs + guides  
✅ **Portable**: Works across any Elastic cluster  

## Next Steps

1. Create directory structure
2. Set up Kibana-as-code tooling
3. Build initial dashboard configs
4. Create data generation scripts
5. Write setup documentation
6. Test full workflow
