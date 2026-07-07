# 🤝 Multi-Agent System & LangSmith Observability Guide

## Overview

The Multi-Agent System demonstration (`pages/05_multi_agent_observability.py`) showcases how multiple specialized agents work together to accomplish complex tasks, with full observability through LangSmith tracing.

## Architecture

### Multi-Agent System Components

```
┌─────────────────────────────────────────────────────┐
│         Multi-Agent System (Coordinator)            │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │ 🔍 Researcher    │  │ 📊 Analyst       │        │
│  │ - search         │  │ - analyze_data   │        │
│  │ - validate       │  │ - search         │        │
│  └──────────────────┘  └──────────────────┘        │
│                                                     │
│  ┌──────────────────┐                              │
│  │ 📝 Reporter      │                              │
│  │ - generate_report│                              │
│  │ - validate       │                              │
│  └──────────────────┘                              │
│                                                     │
│  🔍 LangSmith Tracing                              │
│     ├─ Agent Reasoning                             │
│     ├─ Tool Execution                              │
│     └─ Performance Metrics                         │
│                                                     │
└─────────────────────────────────────────────────────┘
```

## Key Classes

### `Agent` Class
Represents a single agent in the system with:
- **name**: Display name (emoji included)
- **role**: Agent's expertise/responsibility
- **tools**: Dictionary of available tools
- **memory**: Conversation history

**Key Methods:**
- `reason(task)`: Agent thinks about the task and decides actions
- `execute_action(action, input)`: Executes a tool
- `clear_memory()`: Resets conversation history

### `MultiAgentSystem` Class
Coordinates all agents:
- **_initialize_agents()**: Creates specialized agents
- **execute_task()**: Runs task through multiple iterations
- **clear_memory()**: Resets entire system
- **get_statistics()**: Returns system metrics

## Agents

### 🔍 Research Agent
**Role**: Information researcher
**Tools**:
- `search_knowledge_base`: Find information
- `validate_information`: Verify accuracy

**Typical Task**: Gathering and validating information

### 📊 Analysis Agent
**Role**: Data analyst
**Tools**:
- `analyze_data`: Extract insights and patterns
- `search_knowledge_base`: Reference knowledge

**Typical Task**: Breaking down complex data

### 📝 Report Agent
**Role**: Report generator
**Tools**:
- `generate_report`: Create comprehensive reports
- `validate_information`: Ensure quality

**Typical Task**: Synthesizing findings into reports

## Tools

All tools are decorated with `@tool` and are `@traceable` for LangSmith monitoring.

### Available Tools

1. **search_knowledge_base(query)**
   - Searches for information
   - Simulates knowledge base lookup
   - Returns: Search results description

2. **analyze_data(data)**
   - Analyzes provided data
   - Extracts key insights
   - Returns: Analysis results

3. **generate_report(topic)**
   - Creates comprehensive reports
   - Returns: Report generation status

4. **validate_information(info)**
   - Validates accuracy
   - Checks consistency
   - Returns: Validation results

## LangSmith Integration

### What Gets Traced

The system uses `@traceable` decorator on:
- `agent_reasoning`: Each agent's reasoning step
- `agent_execution`: Tool execution
- `multi_agent_execution`: Overall task execution

### Observability Features

```python
@traceable(name="agent_reasoning")
def reason(self, task: str) -> str:
    """Agent reasons and decides actions"""
    # Automatically traced by LangSmith
```

### How to View Traces

1. Go to [LangSmith Dashboard](https://smith.langchain.com)
2. Navigate to your project
3. View all traces with:
   - Agent names
   - Reasoning steps
   - Tool calls
   - Execution time
   - Token usage

### Environment Setup

```python
# Auto-configured in the module
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY", "")
os.environ["LANGSMITH_TRACING"] = "true"
```

## Clean Code Principles Applied

### 1. Single Responsibility
- Each agent has a specific role
- Each tool performs one function
- Classes have clear purposes

### 2. Separation of Concerns
- Agent class: manages agent state & reasoning
- MultiAgentSystem class: coordinates agents
- Tools: independent, reusable functions

### 3. Type Hints
```python
def execute_task(self, task: str, max_iterations: int = 3) -> str:
    """Clear parameter and return types"""
```

### 4. Clear Naming
- `reason()` vs ambiguous `process()`
- `execute_action()` vs `run()`
- `get_statistics()` vs `info()`

### 5. Composition Over Inheritance
- Uses composition: agents have tools
- Not inheritance: agent doesn't inherit from Tool

### 6. Minimal Comments
- Code is self-documenting through naming
- Comments only where "why" is non-obvious
- Docstrings on public methods

### 7. No Magic Numbers
- Max iterations as parameter
- Configurable through UI
- Clear defaults

## Usage Flow

```
1. User enters task
   ↓
2. System initializes agents
   ↓
3. For each iteration:
   - Each agent reasons about task
   - Stores reasoning in conversation log
   - (Agents could coordinate further)
   ↓
4. Results displayed with:
   - Iteration breakdown
   - Agent reasoning
   - Tool calls
   ↓
5. LangSmith traces all operations
   ↓
6. User views statistics and history
```

## Example Task Flow

**Task**: "Analyze market trends for 2024"

```
Iteration 1:
├─ Research Agent
│  ├─ Reason: "Need current market data"
│  └─ Execute: search_knowledge_base("2024 market trends")
│
├─ Analyst Agent
│  ├─ Reason: "Waiting for data to analyze"
│  └─ Execute: analyze_data("market trends from 2024")
│
└─ Reporter Agent
   ├─ Reason: "Preparing report template"
   └─ Execute: generate_report("2024 Market Analysis")

LangSmith Dashboard shows:
- Time per agent
- Tool execution details
- Token usage
- Reasoning chains
```

## Extending the System

### Adding a New Agent

```python
def _initialize_agents(self) -> dict[str, Agent]:
    return {
        # ... existing agents ...
        "validator": Agent(
            name="✓ Validation Agent",
            role="quality assurance specialist",
            tools={
                "validate_information": validate_information,
            }
        )
    }
```

### Adding a New Tool

```python
@tool
def custom_tool(input: str) -> str:
    """Your custom tool description"""
    return f"Custom result: {input}"

# Add to tools dictionary
"custom_tool": custom_tool,
```

### Custom Agent Behavior

Edit the `reason()` method to implement custom logic:

```python
def reason(self, task: str) -> str:
    # Custom system prompt per agent
    if self.name == "🔍 Research Agent":
        system_prompt = "You are a research specialist..."
    # ... more customization
```

## Performance Monitoring

The UI displays:

**System Statistics**:
- Number of agents
- Total messages processed
- Conversation entries

**Agent Status**:
- Ready state
- Memory size
- Available tools

**Task Results**:
- Execution time (visible in LangSmith)
- Reasoning steps
- Tool usage

## Troubleshooting

### Agents not executing
- Check GOOGLE_API_KEY is set
- Verify LangChain installation

### LangSmith not tracing
- Set LANGSMITH_API_KEY
- Verify API key is valid
- Check internet connection

### Memory overflow
- Click "Clear System" button
- Reduces memory usage
- Resets all agents

## Best Practices

1. **Keep tasks clear and specific**
   - Agents reason better with concrete goals
   - Avoid ambiguous instructions

2. **Monitor token usage**
   - Check LangSmith for efficiency
   - Optimize long tasks

3. **Use appropriate tools**
   - Each agent has tools for its role
   - Don't overload with irrelevant tools

4. **Review traces regularly**
   - LangSmith shows optimization opportunities
   - Learn from agent reasoning patterns

## Integration Examples

### With External APIs
```python
@tool
def call_external_api(query: str) -> str:
    """Call external API for data"""
    response = requests.get(f"https://api.example.com/search?q={query}")
    return response.json()
```

### With Databases
```python
@tool
def query_database(sql: str) -> str:
    """Query database for information"""
    # Connect to your database
    # Execute query
    # Return results
```

### With Vector Embeddings
```python
@tool
def semantic_search(query: str) -> str:
    """Search embeddings for similar content"""
    # Use vector DB (Pinecone, Weaviate, etc.)
    # Return similar documents
```

## References

- [LangChain Documentation](https://python.langchain.com)
- [LangSmith Tracing](https://docs.smith.langchain.com)
- [Google Generative AI](https://ai.google.dev)
- [Multi-Agent Systems Patterns](https://en.wikipedia.org/wiki/Multi-agent_system)
