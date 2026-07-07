# 🎓 Lecture Guide - AI Agent Architecture Demo

This guide helps you use the demo system in your lecture on "Building AI Agents & Loop Architectures".

---

## 📋 Lecture Flow (60 minutes)

### Opening (5 min)
Show the home page explaining what agents are:
> "Today we're exploring AI agents - systems that can reason, decide, and act autonomously."

### Section 1: ReAct Pattern (15 min)

**Concept:** Reasoning + Acting

**Demo Page:** ReAct Loop Demo

**What to Show:**
1. Enter task: "Plan a 3-day trip to Tokyo for two people on a budget"
2. Watch agent think step-by-step
3. Point out the Thought → Action → Observation cycle
4. Show how agent refines approach based on observations

**Key Points:**
- Agent breaks complex problems into steps
- Each step includes reasoning and action
- Agent learns from observations
- Can handle multi-step tasks

**Discussion:**
- "How does breaking it down help?"
- "Why is observation important?"
- "What would happen without structured thinking?"

**Demo Tasks to Try:**
- "Design a mobile app for tracking plants"
- "Create a workout routine for beginners"
- "Plan a company team building event"

---

### Section 2: Tool Calling (15 min)

**Concept:** Agents use tools to extend capabilities

**Demo Page:** Tool Calling Demo

**What to Show:**
1. Enter request: "What's the weather in Barcelona and save it to my notes"
2. Watch agent decide which tools to use
3. Show tool execution and results
4. Agent integrates results

**Key Points:**
- Agents don't know everything
- Tools extend agent capabilities
- Agent decides which tools to use
- Agent reasons about tool choice

**Available Tools in Demo:**
1. **search_web** - Find information
2. **get_weather** - Get weather data
3. **save_note** - Save important information

**Discussion:**
- "Why can't agents do everything alone?"
- "How does agent choose which tool?"
- "What tools would you add?"

**Demo Tasks to Try:**
- "Search for AI safety papers and save the top one"
- "Get weather for London and save it"
- "Find information about climate change"

---

### Section 3: Memory Systems (15 min)

**Concept:** How agents remember information

**Part A: Short-Term Memory (8 min)**

Demo Page: Short-Term Memory

**What to Show:**
1. Start multi-turn conversation
2. Message 1: "I'm learning about AI agents"
3. Message 2: "What did I say I was learning?"
4. Watch token count grow in sidebar
5. Show agent remembers context

**Key Points:**
- All messages stored in current session
- Agent has full context history
- Token count grows with conversation
- Limited by context window (e.g., 200K tokens)

**Token Cost:**
```
Rough estimate: ~4 characters = 1 token
100 characters = ~25 tokens
1000 characters = ~250 tokens
```

**Discussion:**
- "What's the limit of short-term memory?"
- "Why does token count matter?"
- "What happens at the context limit?"

**Demo Conversation:**
```
Message 1: "My name is Alex, I work in software engineering"
Message 2: "What's my name and what do I do?"
Message 3: "Summarize what you know about me"
Message 4: "How many tokens have we used?"
```

**Part B: Long-Term Memory (7 min)**

Demo Page: Long-Term Memory

**What to Show:**
1. Start conversation with fresh agent
2. Message 1: "I'm studying computer science"
3. Reload page - agent still knows!
4. Show memory file contains learned facts
5. Agent learns and accumulates knowledge

**Key Points:**
- Memory persists between sessions
- Agent extracts and saves facts
- Can be used between conversations
- Essential for stateful agents

**Discussion:**
- "How is this different from short-term?"
- "Where is memory actually stored?"
- "What happens if you clear memory?"

**Demo Conversation:**
```
Session 1:
- User: "I'm a data scientist working on recommendation systems"
- Agent remembers this fact

Session 2 (reload page):
- User: "What's my background?"
- Agent: "You're a data scientist working on recommendation systems"
```

---

### Section 4: Putting It Together (10 min)

**Show:** How concepts work together in real apps

**Example Architecture:**
```
User Input
    ↓
[Agent with ReAct Loop]
    ↓
[Tool Calling Layer]
    ↓
[Short-Term Memory] + [Long-Term Memory]
    ↓
Agent Response
```

**Real-World Application Example:**
Build a personal assistant:

1. **ReAct** - Breaks down "schedule my week" into steps
2. **Tools** - Uses calendar, email, search tools
3. **Short-Term** - Remembers current conversation
4. **Long-Term** - Remembers preferences and patterns

---

## 🎯 Discussion Questions

### Understanding
1. "What's the difference between thinking and acting?"
2. "Why would an agent need multiple tools?"
3. "What's the main difference between short and long-term memory?"

### Application
4. "How would you build a customer service agent?"
5. "What tools would a healthcare chatbot need?"
6. "Where would memory be important?"

### Critical Thinking
7. "What are limitations of this approach?"
8. "How would you debug an agent that makes wrong choices?"
9. "When would you NOT use agents?"

---

## 👥 Interactive Activities (30 min total)

### Activity 1: Predict Agent Behavior (5 min)
Before running:
1. Show task
2. Ask students: "What steps would the agent take?"
3. Ask: "What tools would it use?"
4. Run and compare with predictions

### Activity 2: Build Custom Tools (10 min)
Challenge:
1. Open `pages/tool_calling.py`
2. Show TOOLS list
3. Ask: "What new tool would be useful?"
4. Together, add a new tool (e.g., `calculate_distance`)
5. Test it

**Example Custom Tools:**
- `translate_text` - Translate between languages
- `generate_image` - Generate images
- `calculate_distance` - Calculate between cities
- `convert_currency` - Currency conversion

### Activity 3: Memory Experiment (10 min)
Demonstrate:
1. Open Short-Term Memory
2. Have conversation with agent
3. Show memory growing
4. Switch to Long-Term Memory
5. Show persistent facts

Challenge: "How many tokens until we hit the limit?"

### Activity 4: Modify System Prompt (5 min)
Show:
1. Open a page code
2. Find the system_prompt variable
3. Modify behavior (e.g., "Be a pirate!")
4. Run and see change

---

## 📊 Presentation Tips

### Visual Aids
- Show real-time streaming of agent thinking
- Use the expandable cards for organization
- Point to token counts when discussing memory
- Display memory JSON for transparency

### Timing
- **Demos:** Run once, point out key moments
- **Pauses:** Let students see each step
- **Questions:** Ask before showing answer
- **Hands-on:** Let students try modifications

### Engagement
- Ask "What would you do here?"
- Pause during reasoning for predictions
- Show failures and discuss why
- Make it interactive, not just watching

---

## 🔧 Customization Examples

### Change Model
```python
# In utils/claude_utils.py
MODEL = "claude-haiku-3-5-20241022"  # Faster, cheaper
```

### Modify ReAct Prompt
```python
system_prompt = """You are a problem-solving agent with expertise in [DOMAIN].
Always think step-by-step..."""
```

### Add New Tool
```python
{
    "name": "translate_text",
    "description": "Translate text between languages",
    "input_schema": {
        "type": "object",
        "properties": {
            "text": {"type": "string"},
            "target_language": {"type": "string"}
        },
        "required": ["text", "target_language"]
    }
}
```

### Change Memory File Location
```python
# In pages/long_term_memory.py
MEMORY_FILE = Path("lecture_memory.json")
```

---

## 📈 Expected Learning Outcomes

After the lecture, students should understand:

- ✅ How agents use loops to reason
- ✅ Why tools extend agent capabilities
- ✅ Difference between short and long-term memory
- ✅ How to build simple agent systems
- ✅ Trade-offs in agent design

---

## 🎬 Recording Tips

If recording the lecture:

1. **Test first:** Run through entire demo
2. **Use full screen:** Show app only, no distractions
3. **Narrate clearly:** Explain what you're doing
4. **Pause frequently:** Let viewers digest
5. **Show code:** Brief glimpses of implementation
6. **Highlight:** Use mouse to point to key areas

**Recommended Recording:**
- Screen: Full Streamlit app
- Audio: Clear narration
- Pace: Slow enough to follow
- Length: 30-45 minutes

---

## 📚 Supplementary Materials

### Handouts for Students

Create a PDF with:
- Concept diagrams
- Code snippets
- Links to documentation
- Glossary of terms
- Resources for further learning

### Post-Lecture Resources

Share:
- Link to GitHub repo
- Setup instructions
- Documentation links
- Homework/projects

---

## 🤔 Common Questions from Students

**Q: "Can agents learn from interactions?"**
A: "Yes! That's what long-term memory does. In production, you'd use vector databases."

**Q: "What prevents agents from hallucinating?"**
A: "Good system prompts, tools that ground them in facts, and validation of outputs."

**Q: "How fast is this?"**
A: "Depends on Claude response time - usually 1-5 seconds for streaming."

**Q: "Could an agent do harmful things?"**
A: "Yes, which is why we need careful prompt design and tool limitations."

**Q: "How much does this cost?"**
A: "Depends on usage. Check Anthropic pricing - usually cents per 1M tokens."

---

## 🎯 Homework/Projects

### Project 1: Custom Task Agent
Build an agent for a specific domain:
- Research agent
- Code review agent
- Story generator
- Travel planner

### Project 2: New Tool Implementation
Add 2-3 real tools:
- Real weather API
- Real search API
- Real database integration

### Project 3: Memory Comparison
Analyze trade-offs:
- Implement different memory strategies
- Measure token usage
- Compare performance

### Project 4: System Prompt Engineering
Optimize agent behavior:
- Try different prompts
- Measure success rate
- Document best practices

---

## ✅ Pre-Lecture Checklist

- [ ] Install Python and dependencies
- [ ] Get Anthropic API key
- [ ] Run app successfully: `streamlit run app.py`
- [ ] Test each demo page
- [ ] Try some example tasks
- [ ] Prepare custom tasks for live demo
- [ ] Set up screen sharing if remote
- [ ] Backup code in case of issues
- [ ] Prepare talking points
- [ ] Test recording setup (if applicable)

---

## 🚀 Day-of Checklist

- [ ] Arrive early to test setup
- [ ] Have WiFi working
- [ ] App running on your machine
- [ ] Have backup API key ready
- [ ] Test screen sharing
- [ ] Prepare talking points
- [ ] Have questions ready
- [ ] Note interesting student comments

---

That's everything you need to deliver an engaging lecture on AI agents! Good luck! 🎉
