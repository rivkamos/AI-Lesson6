# 🔍 LangSmith Setup & Best Practices Guide

Complete guide to setting up and using LangSmith for agent observability.

---

## 📋 Table of Contents

1. [Quick Setup](#quick-setup)
2. [Dashboard Navigation](#dashboard-navigation)
3. [Tracing Concepts](#tracing-concepts)
4. [Monitoring Agents](#monitoring-agents)
5. [Cost Tracking](#cost-tracking)
6. [Debugging](#debugging)
7. [Best Practices](#best-practices)
8. [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Setup

### Step 1: Create LangSmith Account

1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Sign up (free tier available)
3. Verify email
4. Create your first project

### Step 2: Get API Key

1. Click your **profile** (top right)
2. Select **API keys**
3. Create new API key
4. Copy the key

### Step 3: Set Environment Variables

**PowerShell:**
```powershell
$env:LANGSMITH_API_KEY = "your-api-key-here"
$env:LANGSMITH_PROJECT = "your-project-name"
$env:LANGSMITH_TRACING = "true"
```

**Or add to `.env` file:**
```
LANGSMITH_API_KEY=your-api-key-here
LANGSMITH_PROJECT=your-project-name
LANGSMITH_TRACING=true
```

**Note:** If `LANGSMITH_PROJECT` is not set, traces go to default project: `multi-agent-observability-demo`

### Step 4: Verify Connection

```python
from langsmith import traceable

@traceable(name="test")
def test_function():
    return "If you see this in LangSmith, it works!"

test_function()
```

---

## 📊 Dashboard Navigation

### Main Views

#### Projects
- **Where:** Top navigation
- **Purpose:** Organize traces by project
- **Use:** One project per application
- **Features:** Filter, search, analytics

#### Traces
- **Where:** Main dashboard tab
- **Purpose:** View all execution traces
- **Columns:**
  - Timestamp
  - Name/Operation
  - Duration (ms)
  - Tokens used
  - Status (✅/❌)
- **Filters:**
  - Date range
  - Status
  - Duration
  - Cost

#### Runs
- **Where:** Left sidebar
- **Purpose:** Detailed view of single execution
- **Shows:**
  - Input/output
  - Nested calls
  - Errors
  - Latency breakdown

#### Datasets
- **Where:** Left sidebar
- **Purpose:** Store test cases
- **Use:** Evaluation and testing

### Trace Details View

When you click on a trace:

```
Trace: agent_reasoning
├─ Inputs
│  ├─ task: "Analyze market trends"
│  └─ iteration: 1
├─ Outputs
│  └─ reasoning: "Need current data..."
├─ Metadata
│  ├─ Duration: 1,234 ms
│  ├─ Tokens: 145
│  └─ Cost: $0.00234
├─ Child Runs
│  ├─ search_knowledge_base (892 ms)
│  └─ llm.invoke (342 ms)
└─ Errors (if any)
```

---

## 🔗 Tracing Concepts

### What Gets Traced

1. **Function Calls**
   ```python
   @traceable(name="my_function")
   def my_function(x: str) -> str:
       return f"Processed: {x}"
   ```

2. **Tool Calls**
   ```python
   @tool
   def my_tool(input: str) -> str:
       """This tool is traced"""
       return f"Tool result: {input}"
   ```

3. **LLM Invocations**
   ```python
   response = llm.invoke(messages)
   # Automatically traced if using LangChain
   ```

4. **Agent Reasoning**
   ```python
   @traceable(name="agent_think")
   def think(self, task: str) -> str:
       return llm.invoke(task).content
   ```

### Trace Hierarchy

```
Root Trace: execute_task
├─ Trace: agent_reasoning (researcher)
│  ├─ Trace: search_knowledge_base
│  │  └─ Tool: search (actual tool execution)
│  └─ LLM Call: generate_response
│
├─ Trace: agent_reasoning (analyst)
│  ├─ Trace: analyze_data
│  │  └─ Tool: analyze (actual tool execution)
│  └─ LLM Call: generate_analysis
│
└─ Trace: agent_reasoning (reporter)
   ├─ Trace: generate_report
   │  └─ Tool: generate_report (actual tool execution)
   └─ LLM Call: format_report
```

---

## 🤖 Monitoring Agents

### Agent Run Metrics

**Track these for each agent:**

```
Agent: Research Agent
├─ Total Runs: 24
├─ Success Rate: 95.8%
├─ Avg Duration: 2.3s
├─ Avg Tokens: 312
├─ Total Cost: $0.45
├─ Most Used Tool: search_knowledge_base
└─ Error Rate: 4.2%
```

### Creating Agent-Specific Filters

1. **By Agent Name:**
   ```
   Filter: name contains "research_agent"
   ```

2. **By Tool Usage:**
   ```
   Filter: tags contains "tool:search"
   ```

3. **By Time:**
   ```
   Filter: created_at > "2024-01-15"
   ```

4. **By Status:**
   ```
   Filter: status = "error"
   ```

### Agent Performance Analysis

**Dashboard Features:**

1. **Latency Analysis**
   - Which agents are slowest?
   - Where are bottlenecks?
   - How to optimize?

2. **Error Tracking**
   - Error frequency
   - Error types
   - Error patterns

3. **Tool Usage**
   - Most used tools
   - Tool success rates
   - Tool performance

4. **Token Usage**
   - Cost per agent
   - Token trends
   - Usage patterns

---

## 💰 Cost Tracking

### Understanding Costs

**Cost = (Input Tokens × Input Price) + (Output Tokens × Output Price)**

For Gemini 2.5 Flash:
- Input: ~$0.075 per 1M tokens
- Output: ~$0.30 per 1M tokens

### Tracking in LangSmith

1. **Per Trace:**
   - View cost in trace details
   - Usually $0.0001 - $0.01

2. **Per Agent:**
   - Sum costs by agent name
   - Identify expensive agents
   - Optimize high-cost paths

3. **Over Time:**
   - Dashboard shows cost trends
   - Daily/weekly summaries
   - Budget alerts (Pro plan)

### Cost Optimization Tips

1. **Use Shorter Prompts**
   ```python
   # Bad - 450 tokens
   prompt = """You are a helpful AI assistant...
   [100 lines of instructions]"""
   
   # Good - 50 tokens
   prompt = "Analyze: {data}"
   ```

2. **Batch Operations**
   ```python
   # Bad - 3 separate calls
   for item in items:
       llm.invoke(f"Analyze {item}")
   
   # Good - 1 batch call
   llm.invoke(f"Analyze: {', '.join(items)}")
   ```

3. **Cache Prompts**
   ```python
   # Use prompt caching (if available)
   system_prompt = """Long system instruction...
   (cached, only paid once)"""
   ```

4. **Optimize Model Selection**
   - Use cheaper model for simple tasks
   - Use expensive model only when needed
   - Monitor cost/quality tradeoff

---

## 🐛 Debugging with LangSmith

### Finding Issues

**1. Error Traces**
- Filter: `status = "error"`
- View error message
- See input that caused error
- Check stack trace

**2. Performance Issues**
- Sort by duration (longest first)
- Identify slow operations
- Check for bottlenecks
- Optimize identified areas

**3. Token Usage Spikes**
- Look for unexpected token jumps
- Compare similar traces
- Find wasteful operations
- Optimize prompt or model

### Example: Debugging an Agent

```
Symptom: Agent response is slow (8s vs normal 2s)

Investigation Steps:
1. Filter traces: agent_name = "analyst"
2. Look at recent traces
3. Check duration breakdown:
   ├─ search_knowledge_base: 6.2s (SLOW!)
   ├─ analyze_data: 0.8s
   └─ llm.invoke: 1.0s

Solution: search_knowledge_base is slow
- Check if external API is down
- Add timeout
- Switch to cache
- Use different data source
```

### Debugging Tools

1. **Trace Comparison**
   - Open two traces side-by-side
   - Compare inputs/outputs
   - Find differences

2. **Error Stack**
   - View full error message
   - See where it occurred
   - Check inputs

3. **Latency Breakdown**
   - See time for each operation
   - Identify bottlenecks
   - Plan optimizations

---

## ⭐ Best Practices

### 1. Naming Conventions

```python
# ✅ Good - Clear, hierarchical
@traceable(name="agent:researcher:search_phase")
def search(self, query: str) -> str:
    pass

# ❌ Bad - Generic, unclear
@traceable(name="run")
def run(self, x) -> str:
    pass
```

### 2. Structured Outputs

```python
# ✅ Good - Structured data in trace
return {
    "status": "success",
    "results": results,
    "confidence": 0.95,
    "tokens_used": 234
}

# ❌ Bad - Unstructured string
return f"Results: {results}"
```

### 3. Error Handling

```python
# ✅ Good - Trace errors but handle gracefully
try:
    result = call_api()
except Exception as e:
    logger.error(f"API failed: {e}")
    return fallback_result

# ❌ Bad - Silent failures
try:
    result = call_api()
except:
    return None  # Can't see in traces!
```

### 4. Regular Monitoring

- Review dashboard daily
- Check error trends
- Monitor costs
- Optimize slow operations

### 5. Project Organization

```
Projects:
├─ Production (high volume)
├─ Development (frequent changes)
├─ Testing (evaluation)
└─ Research (experiments)
```

---

## 🔧 Troubleshooting

### Traces Not Appearing

**Problem:** You're running code but nothing shows in LangSmith

**Solutions:**

1. **Check API Key:**
   ```python
   import os
   print(os.getenv("LANGSMITH_API_KEY"))
   ```

2. **Verify Environment Variable:**
   ```python
   os.environ["LANGSMITH_TRACING"] = "true"
   ```

3. **Restart Python:**
   - Environment variables set during runtime
   - Restart interpreter after setting

4. **Check Network:**
   - LangSmith needs internet
   - Verify firewall allows connections

### Incomplete Traces

**Problem:** Some tool calls missing from traces

**Cause:** Tools not decorated with `@tool` or `@traceable`

**Solution:**
```python
# ✅ Correct
@tool
def my_tool(input: str) -> str:
    return process(input)

# ✅ Also works
@traceable(name="my_function")
def my_function(input: str) -> str:
    return process(input)
```

### Performance Degradation

**Problem:** App slower after enabling LangSmith

**Causes:**
- Network latency (sending to LangSmith)
- Too many traces
- Trace size too large

**Solutions:**
1. Use sampling (Pro feature)
2. Disable for non-critical paths
3. Batch operations
4. Reduce trace verbosity

### Cost Concerns

**Problem:** Unexpected charges

**Solutions:**
1. **Monitor Usage:**
   - Check daily in dashboard
   - Set budget alerts (Pro)

2. **Optimize:**
   - Shorter prompts
   - Cheaper models
   - Batch operations

3. **Control:**
   - Disable tracing for high-volume paths
   - Use sampling

---

## 📚 Additional Resources

### Official Documentation
- [LangSmith Docs](https://docs.smith.langchain.com)
- [API Reference](https://docs.smith.langchain.com/reference)
- [Community Discussions](https://github.com/langchain-ai/langsmith-sdk/discussions)

### Video Tutorials
- [LangSmith Setup](https://www.youtube.com/watch?v=4BxZBzRSxXw)
- [Debugging Agents](https://www.youtube.com/watch?v=hfY-nEf_gv8)
- [Cost Optimization](https://www.youtube.com/watch?v=O7x8pHs-xqo)

### Related Tools
- [LangChain](https://python.langchain.com) - Agent framework
- [LangGraph](https://langgraph.dev) - Agentic workflow
- [LangSmith Feedback](https://docs.smith.langchain.com/user_guide/evaluation/faq/llm_evaluator#logging-and-querying-feedback) - Evaluation

---

## 🎯 Quick Reference

### Common Tasks

**View all agent runs:**
```
Filter: name contains "agent"
Sort by: Created (newest first)
```

**Find errors:**
```
Filter: status = "error"
View: Stack trace + inputs
```

**Track costs:**
```
Dashboard → Analytics → Cost
See: Daily/weekly trends
```

**Compare performance:**
```
Select two traces
Side-by-side view
Compare: Duration, tokens, output
```

**Export data:**
```
Via API: langsmith.runs(filter=...)
Via Dashboard: Download CSV (Pro)
```

---

**Happy Observing! 🔍**

*Last Updated: 2024*
