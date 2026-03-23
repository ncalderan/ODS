# Agent Performance Optimization Notes

## Issue Identified

The agent was taking 130+ seconds to answer simple queries because it was:
1. Making 8+ tool calls for a single question
2. Using inefficient queries (`FROM ods-*` returns 1,000+ results)
3. Calling the same tools multiple times
4. Not following efficient tool selection strategy

## Optimizations Applied

### 1. System Prompt Updates
- **Emphasized efficiency**: "Use MINIMUM number of tools"
- **Clear tool selection**: When to use which tool
- **Explicit rules**: DO NOT call multiple tools for same question
- **Index discovery**: Use `platform.core.list_indices`, NOT `FROM ods-*`

### 2. Tool Description Updates
All specialized tools now include:
- Clear use cases ("Use for 'most common issues' questions")
- Efficiency note ("Use this ONE tool instead of calling multiple tools")
- When to prefer over general ES|QL tool

### 3. Key Changes

**Before:**
- Agent called 8+ tools sequentially
- Used `FROM ods-*` for index discovery (slow, returns all data)
- No guidance on efficiency

**After:**
- Agent uses ONE tool per question
- Uses `platform.core.list_indices` for index discovery
- Clear efficiency rules in system prompt

## Expected Performance

**Before:** 130+ seconds, 8+ tool calls
**After:** 5-15 seconds, 1-2 tool calls

## Tool Usage Guidelines

### Index Discovery
- ❌ `FROM ods-*` (queries all data, slow)
- ✅ `platform.core.list_indices` with pattern `ods-*` (fast, lists indices only)

### Simple Questions
- ❌ Call multiple tools to build answer
- ✅ Use ONE specialized tool that answers the question

### Complex Questions
- ❌ Call multiple tools sequentially
- ✅ Use ONE ES|QL query with all needed aggregations

## Monitoring

Watch for:
- Response times > 30 seconds
- More than 3 tool calls per question
- Repeated tool calls
- Use of `FROM ods-*` instead of `platform.core.list_indices`

## Further Optimization Opportunities

1. **Combine queries**: If question asks for multiple metrics, combine in single ES|QL query
2. **Cache results**: For frequently asked questions
3. **Limit results**: Always use LIMIT in queries
4. **Time ranges**: Default to reasonable ranges (7d, 30d)
