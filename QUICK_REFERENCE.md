# 🚀 Quick Reference Card

## Four Demo Pages at a Glance

### 1️⃣ ReAct Loop Demo
**What:** Watch agent think step-by-step  
**Loop:** Thought → Action → Observation  
**Try:** "Plan a trip to Paris"  
**Key:** Reasoning before acting

### 2️⃣ Tool Calling Demo
**What:** Agent decides which tools to use  
**Tools:** search_web, get_weather, save_note  
**Try:** "What's weather in NYC?"  
**Key:** Agent explains tool choice

### 3️⃣ Short-Term Memory
**What:** Agent remembers this conversation  
**Limit:** Current session only  
**Try:** Multi-turn conversation  
**Key:** Token count grows (context limited)

### 4️⃣ Long-Term Memory
**What:** Agent remembers facts between sessions  
**Storage:** agent_memory.json file  
**Try:** Reload page, agent still remembers  
**Key:** Persistent knowledge accumulation

---

## Vocabulary

| Term | Definition |
|------|-----------|
| **Agent** | AI system that can think, decide, and act |
| **ReAct** | Reasoning + Acting pattern |
| **Tool** | External function agent can call |
| **Token** | Unit of text (≈ 4 characters) |
| **Context** | Messages agent can see (limited size) |
| **Prompt** | Instructions for agent behavior |
| **Streaming** | Real-time response generation |
| **Memory** | Information agent can access/recall |

---

## Common Tasks by Difficulty

### Easy
- "What's 2 + 2?"
- "Tell me about Python"
- "What's the capital of France?"

### Medium
- "Plan a weekend trip"
- "Design a logo for my business"
- "Create a workout routine"

### Hard
- "Analyze this code for bugs"
- "Research and summarize this topic"
- "Help me build a business plan"

---

## How Agents Think

```
1. Understand the task
2. Plan steps needed
3. Execute first step
4. Observe results
5. Adjust plan based on results
6. Repeat until complete
```

---

## Memory Types

### Short-Term (This Session)
```
Pro:  Fast, accurate context
Con:  Lost when session ends
Cost: ~250 tokens per 1000 chars
```

### Long-Term (Files)
```
Pro:  Persists between sessions
Con:  Need to search/retrieve
Cost: One-time save
```

---

## Running the App

```bash
# 1. Activate environment
.\venv\Scripts\activate

# 2. Run app
streamlit run app.py

# 3. Open browser
http://localhost:8501
```

---

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| API key error | Check .env file |
| Module not found | Activate venv, pip install |
| Port in use | Use port 8502 |
| No response | Check internet, API status |
| Memory not saving | Check file permissions |

---

## Code Snippets

### Access Chat History
```python
messages = st.session_state.ltm_messages
```

### Use Tools
```python
response = client.messages.create(
    tools=TOOLS,
    model=MODEL,
    messages=messages
)
```

### Save Memory
```python
import json
with open("memory.json", "w") as f:
    json.dump(data, f)
```

---

## Resources

🔗 **Anthropic**
- Docs: https://docs.anthropic.com/
- Console: https://console.anthropic.com/

🔗 **Streamlit**
- Docs: https://docs.streamlit.io/
- Gallery: https://streamlit.io/gallery

🔗 **This Project**
- Repo: `/demo`
- Docs: See README.md

---

## Key Takeaways

1. **Agents** break complex problems into manageable steps
2. **Tools** give agents power to interact with world
3. **Memory** (short vs long-term) shapes agent capability
4. **Prompts** control agent behavior
5. **Loops** enable iterative problem solving

---

## Prompt Formula

Good prompt = Clear + Specific + Actionable

```
❌ Bad: "Be helpful"
✅ Good: "You are a travel agent. Break tasks into 
         steps. Use search_web tool. Be concise."
```

---

## When to Use Agents

✅ **Use when:**
- Need multi-step reasoning
- Need to call external tools
- Need to remember context
- Need to adapt to new info

❌ **Skip when:**
- Simple question answering
- Real-time response needed
- Private/sensitive data
- Deterministic output required

---

## Token Counting Rule of Thumb

```
100 words    ≈ 130 tokens
1 KB text    ≈ 250 tokens
1 page text  ≈ 1000 tokens
```

Monitor in Short-Term Memory demo!

---

## Interesting Extensions

🔧 **Add these:**
- Integration with real APIs
- Database for long-term memory
- Multi-agent communication
- Performance monitoring
- Cost tracking

---

## Remember

- Always test before production
- Monitor token usage costs
- Validate agent outputs
- Document system prompts
- Keep API keys secure

---

**Last Updated:** 2024
**For Questions:** See README.md
