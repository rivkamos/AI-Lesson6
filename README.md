# 🔍 LangSmith Observability Demo

Complete observability platform for LLM applications and AI agent systems with **LangSmith tracing and monitoring**.

This interactive Streamlit application demonstrates real-world agent architectures with full end-to-end tracing via LangSmith.

---

## 🎯 What You'll Learn

### 📊 Core Concepts with Full Visibility

Each demo page shows a different agent pattern, **all traced in LangSmith**:

#### 📄 Page 1: ReAct Loop
- **What:** Thought → Action → Observation cycle
- **How:** Agent reasons about task, executes tools, observes results
- **LangSmith Traces:** Each reasoning step, tool call, and observation
- **Use Case:** Complex problem solving

#### 🛠️ Page 2: Tool Calling
- **What:** Agents decide which tools to use and when
- **How:** Agent reasons about available tools and their relevance
- **LangSmith Traces:** Tool selection decisions and execution results
- **Use Case:** Multi-capability systems

#### 💬 Page 3: Short-Term Memory
- **What:** Multi-turn conversations with context
- **How:** Agent maintains conversation history and references it
- **LangSmith Traces:** Context growth, token usage, message flow
- **Use Case:** Conversational AI

#### 🧠 Page 4: Long-Term Memory
- **What:** Persistent learning across sessions
- **How:** Agent extracts and stores facts automatically
- **LangSmith Traces:** Memory operations, retrieval, learning
- **Use Case:** Continuous learning systems

#### 🤝 Page 5: Multi-Agent Systems (Primary Demo)
- **What:** Multiple specialized agents collaborate
- **How:** Agents with different roles work together on complex tasks
- **LangSmith Traces:** Agent coordination, reasoning, tool usage
- **Use Case:** Enterprise-scale AI systems

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google Gemini API key
- LangSmith account (free tier available)

### 1. Setup LangSmith

```bash
# Sign up (free)
# https://smith.langchain.com

# Get your API key from dashboard
# Set environment variable:
$env:LANGSMITH_API_KEY = "your-api-key-here"
```

### 2. Setup Google Gemini API

```bash
# Get key from Google AI Studio
# https://aistudio.google.com

$env:GOOGLE_API_KEY = "your-api-key-here"
```

### 3. Install & Run

```bash
# Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`

---

## 📊 LangSmith Dashboard

### Real-Time Monitoring

Every operation in this demo is traced to your LangSmith project:

1. **Agent Runs**
   - See each agent's reasoning process
   - Track decision-making chains
   - Monitor reasoning time

2. **Tool Execution**
   - Tool calls and parameters
   - Execution time and results
   - Success/failure tracking

3. **Token Usage**
   - Real-time token counting
   - Cost estimation
   - Performance metrics

4. **Debugging**
   - Full conversation history
   - Error tracking
   - Call stack visualization

### Accessing Traces

1. Go to [LangSmith Dashboard](https://smith.langchain.com)
2. Select your project
3. Filter by:
   - Agent name
   - Tool type
   - Time range
   - Status

---

## 🏗️ Project Structure

```
demo/
├── app.py                              # Main Streamlit app
├── requirements.txt                    # Dependencies
├── README.md                           # This file
├── MULTI_AGENT_GUIDE.md               # Multi-agent documentation
├── agent_memory.json                   # Auto-created memory
│
├── utils/
│   ├── __init__.py
│   └── claude_utils.py                 # Gemini API utilities
│
└── pages/
    ├── 01_react_loop.py               # ReAct pattern
    ├── 02_tool_calling.py             # Tool calling pattern
    ├── 03_short_term_memory.py        # Context memory
    ├── 04_long_term_memory.py         # Persistent memory
    └── 05_multi_agent_observability.py # Multi-agent system
```

---

## 🔧 Configuration

### Environment Variables

```bash
# Required
GOOGLE_API_KEY=your-gemini-api-key

# Optional (but highly recommended)
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_TRACING=true
```

### Changing Models

Edit `utils/claude_utils.py`:

```python
MODEL = "gemini-2.5-flash"  # Fast, recommended
# MODEL = "gemini-pro"      # More capable
```

### Customizing Agents

Edit `pages/05_multi_agent_observability.py`:

```python
# Add new agent
"validator": Agent(
    name="✓ Validator",
    role="quality assurance",
    tools={...}
)
```

---

## 🎓 Key LangSmith Features Demonstrated

### 1. Tracing

```python
@traceable(name="agent_reasoning")
def reason(self, task: str) -> str:
    """Automatically traced by LangSmith"""
    # Your code here
```

### 2. Tool Monitoring

```python
@tool
def search_knowledge_base(query: str) -> str:
    """Tool execution is traced"""
    return f"Results for {query}"
```

### 3. Performance Metrics

- **Latency:** Measure agent response time
- **Tokens:** Track usage and costs
- **Calls:** Count tool executions
- **Errors:** Monitor failures

### 4. Debugging

- Full execution traces
- Input/output inspection
- Error stack traces
- Performance bottlenecks

---

## 📈 Use Cases

### Education
- Teach LLM agent patterns
- Demonstrate observability importance
- Interactive learning

### Development
- Debug agent behavior
- Optimize performance
- Monitor production

### Production
- Real-time monitoring
- Cost tracking
- Error detection

---

## 🔗 Integration Examples

### With Vector Databases

```python
@tool
def semantic_search(query: str) -> str:
    """Search embeddings - fully traced"""
    # Integration with Pinecone, Weaviate, etc.
```

### With External APIs

```python
@tool
def fetch_weather(location: str) -> str:
    """API calls are traced and monitored"""
    response = requests.get(f"https://api.example.com/weather?location={location}")
    return response.json()
```

### With Databases

```python
@tool
def query_database(sql: str) -> str:
    """Database queries are traced"""
    # Your database integration
```

---

## 📚 LangSmith Documentation

- [LangSmith Docs](https://docs.smith.langchain.com)
- [Tracing Guide](https://docs.smith.langchain.com/tracing)
- [Evaluation](https://docs.smith.langchain.com/evaluation)
- [Monitoring](https://docs.smith.langchain.com/monitoring)

---

## 🐛 Troubleshooting

### Traces Not Appearing in LangSmith

```python
# Verify environment variables
import os
print(os.getenv("LANGSMITH_API_KEY"))  # Should not be None
print(os.getenv("LANGSMITH_TRACING"))  # Should be "true"
```

### API Key Errors

```bash
# Test your keys
# GOOGLE_API_KEY
python -c "import google.genai; print('✅ Gemini OK')"

# LANGSMITH_API_KEY
python -c "from langsmith import traceable; print('✅ LangSmith OK')"
```

### Performance Issues

1. Check LangSmith dashboard for slow operations
2. Review token usage
3. Optimize tool execution
4. Reduce agent iterations

---

## 🎯 Demo Flow

### Recommended Teaching Sequence

1. **Start:** Show LangSmith dashboard setup
2. **Page 1:** ReAct - demonstrate thinking process
3. **Page 2:** Tool Calling - show decision-making
4. **Page 3:** Short-Term Memory - explain context limits
5. **Page 4:** Long-Term Memory - show persistence
6. **Page 5:** Multi-Agent - demonstrate scale
7. **Dashboard:** Show all traces in LangSmith

### Interactive Discussion

- "Why did the agent choose that tool?"
- "How much did each operation cost?"
- "What was the bottleneck?"
- "How would you optimize this?"

---

## 💡 Best Practices

### 1. Always Enable LangSmith
- Cost: Free tier available
- Value: Invaluable debugging info
- Performance: Minimal overhead

### 2. Name Your Traces Clearly
```python
@traceable(name="research_agent:search_phase")
def search(self, query: str) -> str:
    # Clear naming helps in dashboard
```

### 3. Monitor Token Usage
- Track costs in real-time
- Optimize prompts
- Adjust model selection

### 4. Regular Dashboard Review
- Check for errors
- Identify bottlenecks
- Plan optimizations

---

## 🤝 Contributing

Improvements welcome:
- Add new agent patterns
- Enhance visualization
- Add more tools
- Improve documentation

---

## 📝 License

Educational & Development Use

---

## ❓ Support

**LangSmith:**
- [Documentation](https://docs.smith.langchain.com)
- [Discord Community](https://discord.gg/cU2AdEh7)
- [GitHub Issues](https://github.com/langchain-ai/langsmith-sdk)

**This Project:**
- Check MULTI_AGENT_GUIDE.md for detailed architecture
- Review individual page comments for implementation details

---

## 🎓 Learning Resources

### Recommended Reading

- **ReAct:** [Reasoning + Acting in Language Models](https://arxiv.org/abs/2210.03629)
- **Agent Design:** [Building Language Agent Systems](https://arxiv.org/abs/2309.07870)
- **Observability:** [LangSmith Guide](https://docs.smith.langchain.com)

### Next Steps

1. ✅ Run all demos with LangSmith enabled
2. ✅ View traces in dashboard
3. ✅ Modify agents and tools
4. ✅ Build your own agents
5. ✅ Deploy to production with monitoring

---

**Happy Observing! 🔍**
