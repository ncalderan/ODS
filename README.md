# ODS Demo - Operational Data Store for New York State

A repeatable, team-friendly demo showcasing Elasticsearch as a unified Operational Data Store (ODS) with agentic AI capabilities.

## 🎯 Project Overview

This demo demonstrates:
- **Unified Data Store**: Multiple operational data sources in Elasticsearch
- **Real-time Analytics**: Dashboards and visualizations
- **Agentic AI**: Natural language querying via Agent Builder
- **Cross-source Correlation**: Analytics across multiple data sources

## 📊 Current Datasets

### ✅ Ticketing System (Complete)
- IT Service Tickets
- 5,000+ tickets over 30 days
- Categories: Hardware, Software, Network, Access, Other
- Analytics dashboard included
- **Ticket Submission Chatbot** (NEW) - Helps users before submitting tickets

### ✅ Procurement & Contracts (Complete)
- NY State contracts (3,000+ records)
- Procurement policy knowledge base
- **Procurement Search** – New slide in presentation with search interface

### ⏭️ Employee/HR Records (Next)
- Employee records
- Department distribution
- Cross-correlation with tickets

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Elasticsearch cluster (8.0+)
- Kibana access

### Setup Ticketing Dataset

```bash
# 1. Set Elasticsearch connection
export ELASTICSEARCH_HOST="https://your-cluster:9200"
export ELASTICSEARCH_USERNAME="elastic"
export ELASTICSEARCH_PASSWORD="your-password"

# 2. Run automated setup
./scripts/setup-tickets.sh
```

**Or step-by-step:**
```bash
# Generate data
cd data-generation
pip install -r requirements.txt
python generate_tickets.py

# Ingest data
cd ../ingestion/python
python ingest_tickets.py
```

See [docs/TICKETING_SETUP.md](docs/TICKETING_SETUP.md) for detailed instructions.

### Setup Procurement Dataset

```bash
export ELASTIC_ENDPOINT="https://your-cluster.es.region.aws.elastic-cloud.com"
export ELASTIC_API_KEY="your-api-key"
./scripts/setup-procurement.sh
```

The presentation includes a **Procurement Search** slide with a live search interface for contracts.

## 📁 Project Structure

```
ODS/
├── docs/                          # Documentation
│   ├── TICKETING_SETUP.md        # Ticketing dataset setup guide
│   └── DEMO_SCENARIOS.md         # Demo flow (coming soon)
│
├── data-generation/              # Data generation scripts
│   ├── generate_tickets.py      # Generate ticket data
│   ├── generate_knowledge_base.py  # Generate chatbot KB
│   ├── knowledge_base.json      # Chatbot knowledge base
│   └── requirements.txt         # Python dependencies
│
├── ingestion/                    # Data ingestion
│   └── python/
│       ├── ingest_tickets.py    # Ingest tickets to Elasticsearch
│       └── ingest_knowledge_base.py  # Ingest chatbot KB
│
├── kibana-configs/               # Kibana-as-code configurations
│   ├── dashboards/              # Dashboard definitions
│   ├── lens/                    # Lens visualizations
│   └── data-views/              # Data view configs
│
├── agent-builder/               # Agent Builder configurations
│   ├── AGENT_SETUP.md          # Analytics agent setup
│   ├── ticket-submission-agent.md  # Ticket submission chatbot
│   ├── agent-config.json       # Agent configuration
│   └── system-prompt.md         # System prompt
│
├── scripts/                      # Utility scripts
│   ├── setup-tickets.sh         # Automated setup script
│   └── create-ticket-submission-agent.py  # Create chatbot agent
│
└── presentation-app/            # Presentation slides (existing)
```

## 🎨 Architecture Decision

**We build within Kibana/Agent Builder** (not custom frontend) for:
- ✅ **Repeatability**: Version-controlled configs
- ✅ **Team Collaboration**: Standard Elastic tools
- ✅ **Maintenance**: Less custom code
- ✅ **Documentation**: Self-documenting configs

See [ARCHITECTURE.md](ARCHITECTURE.md) for details.

## 📖 Documentation

- [Architecture Overview](ARCHITECTURE.md) - System design and decisions
- [Ticketing Setup Guide](docs/TICKETING_SETUP.md) - Complete setup instructions
- [Agent Builder Setup](agent-builder/AGENT_SETUP.md) - Analytics agent configuration
- [Ticket Submission Chatbot](docs/TICKET_SUBMISSION_CHATBOT_SETUP.md) - Chatbot setup guide
- [UI Integration Guide](docs/UI_INTEGRATION.md) - Integrating chatbot into UI
- [Demo Proposal](DEMO_PROPOSAL.md) - Original proposal and recommendations
- [Conversation Log](CONVERSATION_LOG.md) - Project history

## 🔧 Configuration

### Environment Variables

```bash
# Elasticsearch
export ELASTICSEARCH_HOST="https://your-cluster:9200"
export ELASTICSEARCH_USERNAME="elastic"
export ELASTICSEARCH_PASSWORD="your-password"
export ELASTICSEARCH_VERIFY_CERTS="false"  # "true" for production

# Kibana (for Kibana-as-code)
export KIBANA_URL="https://your-kibana:5601"
export KIBANA_USERNAME="elastic"
export KIBANA_PASSWORD="your-password"
```

## 🎬 Demo Scenarios

### Analytics Queries (ODS Analytics Assistant)

**Natural Language (Agent Builder):**
- "What tickets were submitted in the last week?"
- "What are the most common IT issues?"
- "Show me tickets from the DMV department"
- "What's the average resolution time for password resets?"

**ES|QL:**
```esql
FROM ods-tickets
| WHERE created_date >= NOW() - 7d
| STATS count = COUNT() BY category
| SORT count DESC
```

### Ticket Submission Chatbot (NEW)

**Helps users BEFORE submitting tickets:**

- "How do I reset my password?" → Self-service portal instructions
- "How do I connect to VPN?" → Step-by-step connection guide
- "My email isn't working" → Troubleshooting steps
- "Printer not working" → Quick fixes and setup
- "How do I get training?" → Registration and resources

**Integration Options:**
- Popup in ticket submission form
- Standalone widget on IT portal
- Pre-submission page

See [Ticket Submission Chatbot Setup](docs/TICKET_SUBMISSION_CHATBOT_SETUP.md) for details.

## 🧪 Testing

After setup, verify:

1. **Data ingested**: Check index count
   ```bash
   curl -u elastic:password "https://cluster:9200/ods-tickets/_count"
   ```

2. **Kibana**: Open Discover, verify data appears

3. **Dashboard**: Import and view analytics dashboard

4. **Agent Builder**: Test natural language queries

## 🤝 Team Collaboration

### Adding New Team Members

1. Clone repository
2. Set environment variables
3. Run `./scripts/setup-tickets.sh`
4. Follow [TICKETING_SETUP.md](docs/TICKETING_SETUP.md)

### Making Changes

- **Dashboards**: Edit JSON in `kibana-configs/dashboards/`
- **Data Generation**: Modify scripts in `data-generation/`
- **Documentation**: Update files in `docs/`

All configs are version-controlled for easy collaboration.

## 📝 Next Steps

- [x] Complete Ticketing dataset ✅
- [x] Set up Analytics Agent Builder ✅
- [x] Create Ticket Submission Chatbot ✅
- [ ] Complete Employee/HR dataset
- [ ] Create cross-source analytics dashboard
- [ ] Build UI integration (popup/widget)
- [ ] Document demo scenarios
- [ ] Create presentation integration guide

## 📄 License

Internal use for New York State ODS demo.
