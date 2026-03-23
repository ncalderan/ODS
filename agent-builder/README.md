# Agent Builder Configuration

This directory contains configuration files for the ODS Analytics Assistant - an AI agent that helps users query and analyze IT service ticket data.

## Files

- **`agent-config.json`**: Complete agent configuration (JSON format for reference)
- **`system-prompt.md`**: Detailed system prompt with guidelines and examples
- **`AGENT_SETUP.md`**: Step-by-step setup instructions
- **`tools/esql-queries.md`**: ES|QL query templates and examples

## Quick Start

1. **Read Setup Guide**: See [AGENT_SETUP.md](AGENT_SETUP.md) for detailed instructions
2. **Create Knowledge Base**: Set up knowledge base with `ods-tickets` index
3. **Create Agent**: Configure agent with system prompt and tools
4. **Test**: Try sample queries to verify it works

## Agent Capabilities

The ODS Analytics Assistant can:

- ✅ Answer questions about ticket counts and statistics
- ✅ Analyze tickets by category, status, priority, department
- ✅ Provide time-based trends and patterns
- ✅ Calculate resolution times and SLA metrics
- ✅ Perform complex aggregations using ES|QL
- ✅ Search ticket descriptions and content

## Sample Queries

- "What tickets were submitted in the last week?"
- "What are the most common IT issues?"
- "Show me tickets from the DMV department"
- "What's the average resolution time for password resets?"
- "How many critical tickets are still open?"
- "Which departments submit the most tickets?"

## Configuration Structure

```
agent-builder/
├── agent-config.json          # Agent configuration (reference)
├── system-prompt.md           # System prompt details
├── AGENT_SETUP.md            # Setup instructions
├── README.md                 # This file
└── tools/
    └── esql-queries.md       # ES|QL query templates
```

## Notes

- The agent configuration uses JSON format for reference, but setup is done via Kibana UI
- ES|QL queries are executed dynamically based on user questions
- Knowledge base provides semantic search over ticket descriptions
- System prompt guides the agent's behavior and response style

## Next Steps

After setting up the agent:

1. Test with various query types
2. Fine-tune system prompt based on results
3. Add more tools/actions as needed
4. Extend to include Employee/HR dataset when ready
