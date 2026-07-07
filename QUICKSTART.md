# ⚡ LangSmith Observability Demo - Quick Start

Get up and running in 5 minutes!

---

## 1️⃣ Get Your API Keys (2 min)

### Google Gemini API Key
1. Go to [aistudio.google.com](https://aistudio.google.com)
2. Click "Get API Key" → "Create API Key"
3. Copy the key

### LangSmith API Key
1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Sign up (free)
3. Profile → API Keys → Create new
4. Copy the key

---

## 2️⃣ Set Environment Variables (1 min)

**PowerShell:**
```powershell
# Navigate to project directory
cd "C:\Users\user1\Desktop\וולף\AI\שיעור 6\demo"

# Set API keys
$env:GOOGLE_API_KEY = "your-gemini-key"
$env:LANGSMITH_API_KEY = "your-langsmith-key"
$env:LANGSMITH_PROJECT = "your-project-name"  # Optional, defaults to "multi-agent-observability-demo"
$env:LANGSMITH_TRACING = "true"
```

**Verify it worked:**
```powershell
echo $env:GOOGLE_API_KEY
echo $env:LANGSMITH_API_KEY
```

---

## 3️⃣ Install & Run (2 min)

```powershell
# Install dependencies
pip install -r requirements.txt

# Start the app
streamlit run app.py
```

Browser opens → `http://localhost:8501`

---

## 4️⃣ Run a Demo

### First Time? Start Here:
1. **Choose "🤝 סוכנים מרובים + LangSmith"**
2. **Enter a task:** e.g., "Analyze market trends for 2024"
3. **Click "▶️ הפעל"**
4. **Watch agents work in real-time**

---

## 5️⃣ View Traces in LangSmith

1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Your traces appear in the **Traces** tab
3. Click any trace to see:
   - Agent reasoning
   - Tool calls
   - Token usage
   - Performance metrics

---

## 🎯 What You're Looking At

### Multi-Agent System Demo

```
Your Input: "Analyze market trends"
    ↓
🔍 Research Agent
  ├─ Reasoning: "Need current market data"
  └─ Tool: search_knowledge_base
    ↓
📊 Analysis Agent
  ├─ Reasoning: "Analyze the data"
  └─ Tool: analyze_data
    ↓
📝 Reporter Agent
  ├─ Reasoning: "Create report"
  └─ Tool: generate_report
    ↓
✅ Results displayed
🔍 All operations traced in LangSmith
```

---

## 📊 LangSmith Dashboard

After running the demo:

1. **Traces Tab** → See all agent operations
2. **Click a trace** → View details:
   ```
   Duration: 2.3s
   Tokens: 345
   Cost: $0.0045
   Agent: Research Agent
   Status: ✅ Success
   ```
3. **See child traces** → Individual tool calls

---

## 🎓 Try These Demos

| Demo | What It Shows | LangSmith Traces |
|------|---|---|
| **ReAct Loop** | Agent thinking step-by-step | Each reasoning cycle |
| **Tool Calling** | Agent choosing tools | Tool selection logic |
| **Short-Term Memory** | Context in conversations | Growing token usage |
| **Long-Term Memory** | Learning across sessions | Memory operations |
| **Multi-Agent** ⭐ | Multiple agents collaborating | Entire orchestration |

---

## 💡 Pro Tips

### Tip 1: Name Your Tasks Clearly
```
❌ Bad:  "do something"
✅ Good: "Analyze Q1 2024 sales data"
```
→ Clearer traces in LangSmith

### Tip 2: Monitor Costs
```
Check LangSmith dashboard → Analytics → Cost
Daily usage displayed
```

### Tip 3: Debug with Traces
```
Agent acting weird?
1. Go to LangSmith
2. Find the agent run
3. Click to see reasoning
4. Find the issue
```

### Tip 4: Try Multiple Runs
```
Same task, different behavior?
→ Compare traces side-by-side
→ Find what changed
```

---

## 🔗 Key Links

- **LangSmith:** https://smith.langchain.com
- **Gemini API:** https://aistudio.google.com
- **LangChain Docs:** https://python.langchain.com
- **This Project:** See README.md for full docs

---

## ❓ Quick Troubleshooting

### "No API Key found"
```powershell
# Make sure you set these BEFORE starting streamlit:
$env:GOOGLE_API_KEY = "your-key"
$env:LANGSMITH_API_KEY = "your-key"

# Then restart streamlit:
streamlit run app.py
```

### "Traces not in LangSmith"
```powershell
# Verify environment variable:
echo $env:LANGSMITH_API_KEY

# Should NOT be empty
```

### "App runs slow"
1. Check LangSmith dashboard for slow operations
2. Reduce max_iterations (in UI)
3. Use faster model (already using fastest)

---

## 📚 Next Steps

### Learn More
1. Read full **README.md** for complete guide
2. Check **MULTI_AGENT_GUIDE.md** for architecture
3. Review **LANGSMITH_SETUP.md** for advanced features

### Customize
1. Edit agents in `pages/05_multi_agent_observability.py`
2. Add new tools
3. Modify system prompts

### Deploy
1. Set up LangSmith production project
2. Deploy app to cloud
3. Monitor agents in production

---

## 🎉 You're Ready!

1. ✅ API keys set
2. ✅ Dependencies installed
3. ✅ App running
4. ✅ Viewing traces
5. ✅ Understanding agents

**Start with Multi-Agent demo (Page 5) and watch your agents work! 🚀**

---

**Questions? Check the docs or visit [LangSmith Discord](https://discord.gg/cU2AdEh7)**
