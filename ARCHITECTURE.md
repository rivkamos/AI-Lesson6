# 🏗️ LangSmith Observability Demo - Architecture

Complete system architecture and design patterns.

---

## 📐 System Architecture

```
┌─────────────────────────────────────────────────────────┐
│           Streamlit Application (app.py)                │
│  - Page navigation                                       │
│  - UI/UX management                                      │
│  - Demo selection                                        │
└──────────────┬──────────────────────────────────────────┘
               │
        ┌──────┴──────────────────────┬──────────┬──────────┬──────────┐
        │                             │          │          │          │
    ┌───▼────────┐         ┌─────────▼──┐ ┌────▼───┐ ┌──────▼────┐ ┌──▼────────┐
    │ ReAct Loop │         │ Tool Call  │ │Short ST│ │ Long Term │ │ Multi-   │
    │ Demo       │         │ Demo       │ │Memory  │ │ Memory    │ │ Agent    │
    │ (01)       │         │ (02)       │ │ (03)   │ │ (04)      │ │ (05)     │
    └────────────┘         └────────────┘ └────────┘ └───────────┘ └──────────┘
                                                            ▲
                                                            │
                                           ┌────────────────┘
                                           │
                                    ┌──────▼──────────┐
                                    │ Google Gemini   │
                                    │ LLM (2.5 Flash) │
                                    └─────────────────┘
                                           ▲
                                           │
                                    ┌──────▼──────────────────┐
                                    │   LangSmith Tracing      │
                                    │ - @traceable decorators  │
                                    │ - Tool monitoring        │
                                    │ - Performance metrics    │
                                    └──────────────────────────┘
                                           ▲
                                           │
                                    ┌──────▼──────────────────────┐
                                    │  LangSmith Dashboard         │
                                    │  (smith.langchain.com)       │
                                    │ - Trace visualization        │
                                    │ - Performance analytics      │
                                    │ - Cost tracking              │
                                    │ - Error monitoring           │
                                    └──────────────────────────────┘
```

---

## 🤝 Multi-Agent System Architecture

### Core Components

```
MultiAgentSystem (Orchestrator)
│
├─ Agent: Research Agent 🔍
│  ├─ Role: Information researcher
│  ├─ Tools:
│  │  ├─ search_knowledge_base
│  │  └─ validate_information
│  └─ Memory: Conversation history
│
├─ Agent: Analysis Agent 📊
│  ├─ Role: Data analyst
│  ├─ Tools:
│  │  ├─ analyze_data
│  │  └─ search_knowledge_base
│  └─ Memory: Conversation history
│
└─ Agent: Report Agent 📝
   ├─ Role: Report generator
   ├─ Tools:
   │  ├─ generate_report
   │  └─ validate_information
   └─ Memory: Conversation history
```

### Execution Flow

```
User Task Input
    │
    ▼
┌─────────────────────────────────────────┐
│ MultiAgentSystem.execute_task()         │
│ @traceable("system:task_execution")     │
└────────────────┬────────────────────────┘
                 │
        ┌────────┴────────┬────────────────┬─────────────────┐
        │                 │                │                 │
   Iteration 1       Iteration 2      Iteration 3       ...
        │                 │                │
    ┌───▼────────────┐    │                │
    │ Research Agent │    │                │
    ├─ Reason()     │    │                │
    │ @traceable()  │    │                │
    ├─ Tool Call    │    │                │
    └───┬────────────┘    │                │
        │                 │                │
    ┌───▼────────────┐    │                │
    │ Analysis Agent │    │                │
    ├─ Reason()     │    │                │
    │ @traceable()  │    │                │
    ├─ Tool Call    │    │                │
    └───┬────────────┘    │                │
        │                 │                │
    ┌───▼────────────┐    │                │
    │ Report Agent   │    │                │
    ├─ Reason()     │    │                │
    │ @traceable()  │    │                │
    ├─ Tool Call    │    │                │
    └───┬────────────┘    │                │
        │                 │                │
        └─────────────────┴────────────────┴──────────────────┐
                                                              │
                            ┌─────────────────────────────────┘
                            │
                        ┌───▼──────────────────────┐
                        │ Store in conversation_log│
                        │ (Streamlit display)      │
                        └───┬──────────────────────┘
                            │
                     ┌──────▼──────────┐
                     │ Return results  │
                     │ Display in UI   │
                     └─────────────────┘
```

---

## 🔗 Tracing Hierarchy

### Trace Names (for LangSmith filtering)

```
Namespace Convention: domain:component:operation

System Level:
├─ system:task_execution
│  ├─ (all operations within this task)
│  └─ Duration: total task time

Agent Level:
├─ agent:reasoning
│  ├─ Input: task description
│  ├─ Output: agent's reasoning
│  └─ Duration: thinking time
│
└─ agent:tool_execution
   ├─ Input: tool_name, parameters
   ├─ Output: tool result
   └─ Duration: execution time

Tool Level:
└─ tool:search (automatically from @tool decorator)
   ├─ Input: query
   ├─ Output: search results
   └─ Duration: tool time
```

### Example Trace Structure

```
Trace: system:task_execution (2234 ms) ✅
├─ Task: "Analyze market trends"
├─ Inputs: {task: "Analyze..."}
├─ Outputs: {result: "Analysis complete"}
│
├─ Trace: agent:reasoning (892 ms) ✅
│  ├─ Agent: Research Agent
│  ├─ Reasoning: "Need market data..."
│  └─ Child: agent:tool_execution
│     └─ Tool: search_knowledge_base (450 ms)
│
├─ Trace: agent:reasoning (756 ms) ✅
│  ├─ Agent: Analysis Agent
│  ├─ Reasoning: "Analyzing data..."
│  └─ Child: agent:tool_execution
│     └─ Tool: analyze_data (380 ms)
│
└─ Trace: agent:reasoning (586 ms) ✅
   ├─ Agent: Report Agent
   ├─ Reasoning: "Creating report..."
   └─ Child: agent:tool_execution
      └─ Tool: generate_report (250 ms)
```

---

## 💾 Data Flow

### Input to Output

```
1. User enters task in Streamlit
   │
2. Task passed to MultiAgentSystem
   │
3. System.execute_task() creates top-level trace
   │
4. For each agent:
   a. Agent.reason() creates "agent:reasoning" trace
      - Input: task description
      - Agent thinks (LLM call)
      - Output: reasoning/decision
   
   b. If action needed:
      - Agent.execute_action() creates "agent:tool_execution" trace
      - Tool executes (traced)
      - Returns result
   
   c. Store in conversation_log
      - Agent name
      - Role
      - Reasoning
      - Iteration number
   │
5. All traces sent to LangSmith
   │
6. Results displayed in Streamlit
   │
7. User can:
   - View results in UI
   - Click to expand details
   - Go to LangSmith for full traces
```

### Memory Management

```
Session State (Streamlit):
├─ multi_agent_system
│  ├─ agents{}
│  │  ├─ Research Agent
│  │  │  ├─ memory[] ← Conversation history
│  │  │  ├─ tools{}
│  │  │  └─ role: "information researcher"
│  │  ├─ Analysis Agent
│  │  │  ├─ memory[]
│  │  │  ├─ tools{}
│  │  │  └─ role: "data analyst"
│  │  └─ Report Agent
│  │     ├─ memory[]
│  │     ├─ tools{}
│  │     └─ role: "report generator"
│  │
│  └─ conversation_log[] ← What gets displayed
│
└─ mas_history[] ← Task history for UI display
```

---

## 🎯 Design Patterns Used

### 1. Single Responsibility Principle
```python
# ✅ Each class has ONE job
class Agent:
    """Manages single agent behavior"""

class MultiAgentSystem:
    """Coordinates multiple agents"""

# ✅ Each method does ONE thing
def reason(self, task) -> str:
    """Agent thinks about task"""

def execute_action(self, action, input) -> str:
    """Execute a single tool"""
```

### 2. Composition Over Inheritance
```python
# ✅ Agents have tools (composition)
class Agent:
    def __init__(self, tools: dict):
        self.tools = tools

# ❌ Not: class Agent(Tool) - inheritance
```

### 3. Decorator Pattern (LangSmith)
```python
# ✅ Add tracing without changing code
@traceable(name="agent:reasoning")
def reason(self, task: str) -> str:
    # Code unchanged, tracing added
    return llm.invoke(task).content

# LangSmith automatically:
# - Captures inputs
# - Measures duration
# - Captures outputs
# - Sends to dashboard
```

### 4. Strategy Pattern (Tools)
```python
# ✅ Different tools, same interface
tools = {
    "search": search_knowledge_base,
    "analyze": analyze_data,
    "report": generate_report,
}

# Execute any tool with same method
def execute_action(self, tool_name, input):
    return self.tools[tool_name](input)
```

### 5. Observer Pattern (Tracing)
```python
# ✅ LangSmith "observes" all operations
@traceable()
def any_function():
    # LangSmith watches without changing logic
    return result
```

---

## 📊 Performance Considerations

### Optimization Points

1. **LLM Calls**
   - Uses Gemini 2.5 Flash (fastest + cheaper)
   - No prompt caching (feature not available)
   - Context limited to current conversation

2. **Tool Execution**
   - Mock tools (instant response)
   - In production: use actual APIs/databases
   - Consider caching for repeated queries

3. **Iteration Limits**
   - Default: 3 iterations per task
   - User can adjust in UI
   - Prevents runaway costs

4. **Tracing Overhead**
   - LangSmith has minimal overhead
   - ~50-100ms added per trace
   - Value gained exceeds cost

### Scaling Considerations

```
Single Agent (page 1-4):
- Fast: <1 second
- Cost: ~$0.0001
- Tokens: ~100-200

Multi-Agent (page 5):
- Moderate: 2-5 seconds
- Cost: ~$0.001-0.005
- Tokens: ~500-2000

Production Scale:
- Many agents
- Frequent calls
- Use LangSmith for monitoring
- Set cost alerts
```

---

## 🔐 Security Considerations

### API Key Management

```python
# ✅ Good - from environment
api_key = os.getenv("GOOGLE_API_KEY")

# ❌ Bad - hardcoded
api_key = "sk-1234567890..."

# ✅ Safe storage
# .env file (in .gitignore)
# Environment variables
# Secret manager (production)
```

### LangSmith Data

```
All traces include:
- Input/output (could be sensitive)
- Execution times
- Tool usage patterns
- Costs

Security:
- LangSmith uses encryption
- API key protects your data
- Never share API keys
- Review shared projects carefully
```

---

## 📈 Monitoring & Metrics

### Key Metrics to Track

```
Per Agent:
├─ Success rate %
├─ Avg duration (ms)
├─ Tokens per run
├─ Cost per run
└─ Error frequency

Per Tool:
├─ Call count
├─ Success rate %
├─ Avg duration
└─ Error types

System:
├─ Total cost
├─ Total tokens
├─ Error rate
└─ Throughput (calls/sec)
```

### LangSmith Dashboard Metrics

```
Available in Dashboard:
- Latency (P50, P95, P99)
- Token usage trends
- Cost breakdown
- Error rates
- Success/failure ratio
- User feedback (if enabled)
```

---

## 🔄 Integration Points

### With External Systems

```
Agent System
├─ Vector DB (semantic search)
├─ Traditional DB (data queries)
├─ APIs (external services)
├─ File systems (document storage)
└─ Message queues (async processing)

Each integration is traced by LangSmith
```

### Example Integration

```python
@tool
def query_database(sql: str) -> str:
    """Query database - fully traced by LangSmith"""
    # This tool call is traced
    connection = get_db_connection()
    result = connection.execute(sql)
    return format_result(result)

# In LangSmith dashboard:
# - Tool call captured
# - Duration measured
# - Parameters visible
# - Result logged
# - Errors tracked
```

---

## 📚 File Organization

### Code Structure

```
pages/05_multi_agent_observability.py
│
├─ Tool definitions (@tool decorated)
│  ├─ search_knowledge_base()
│  ├─ analyze_data()
│  ├─ generate_report()
│  └─ validate_information()
│
├─ Agent class
│  ├─ __init__()
│  ├─ reason() [@traceable]
│  ├─ execute_action() [@traceable]
│  └─ clear_memory()
│
├─ MultiAgentSystem class
│  ├─ __init__()
│  ├─ _initialize_agents()
│  ├─ execute_task() [@traceable]
│  ├─ clear_memory()
│  └─ get_statistics()
│
└─ show_multi_agent_demo()
   ├─ UI setup
   ├─ Session state
   ├─ Input handling
   ├─ Task execution
   ├─ Results display
   └─ LangSmith info
```

### Documentation Files

```
demo/
├─ README.md ← Start here
├─ QUICKSTART.md ← Get running in 5 min
├─ LANGSMITH_SETUP.md ← LangSmith guide
├─ MULTI_AGENT_GUIDE.md ← Architecture details
├─ ARCHITECTURE.md ← This file
└─ requirements.txt
```

---

## 🚀 Deployment Considerations

### Development
- All traces go to development project
- Free tier sufficient
- No cost concerns

### Production
```
- Separate LangSmith project
- Cost monitoring enabled
- Alert thresholds set
- Regular review cycle
- Integration with monitoring tools
```

### Scaling
```
- Add more agents as needed
- Use LangSmith for performance tuning
- Cache common queries
- Optimize prompts
- Monitor costs daily
```

---

## 🎯 Key Takeaways

1. **Architecture**: Multi-agent system with clear separation of concerns
2. **Tracing**: Every operation traced via LangSmith with hierarchical naming
3. **Observability**: Full visibility into agent behavior and performance
4. **Clean Code**: Single responsibility, composition, type hints
5. **Scalability**: Pattern works from 1 agent to many agents
6. **Debugging**: LangSmith dashboard essential for understanding behavior

---

**Architecture designed for clarity, observability, and production readiness.**
