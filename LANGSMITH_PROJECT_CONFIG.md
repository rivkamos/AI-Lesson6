# 🔍 LangSmith Project Configuration

Quick guide to setting up LangSmith project names.

---

## 🎯 Default Behavior

**Without `LANGSMITH_PROJECT` set:**
- All traces go to: `multi-agent-observability-demo`
- Automatically created on first trace
- Free tier sufficient

---

## ⚙️ How to Set Project Name

### Option 1: PowerShell (Temporary)

```powershell
# Set for current session only (lost after closing PowerShell)
$env:LANGSMITH_PROJECT = "my-custom-project"

# Verify it's set
echo $env:LANGSMITH_PROJECT

# Start app
streamlit run app.py
```

### Option 2: PowerShell Profile (Permanent)

```powershell
# Add to your PowerShell profile
# (executed every time you open PowerShell)

# Edit profile
notepad $PROFILE

# Add these lines:
$env:GOOGLE_API_KEY = "your-key"
$env:LANGSMITH_API_KEY = "your-key"
$env:LANGSMITH_PROJECT = "my-project-name"
```

### Option 3: .env File

Create or edit `.env` file in project root:

```
GOOGLE_API_KEY=your-gemini-key
LANGSMITH_API_KEY=your-langsmith-key
LANGSMITH_PROJECT=my-custom-project
```

Then load it (Python will auto-load from `python-dotenv`):

```bash
streamlit run app.py
```

---

## 📋 Project Naming Conventions

### Organization by Purpose

```
Development:
├─ multi-agent-observability-demo  (default, for testing)
├─ development                      (ongoing development)
└─ testing                          (test runs)

Production:
├─ production-agents               (live system)
├─ production-monitoring           (high-volume)
└─ production-research             (experiments)

Learning:
├─ learning-agents                (tutorial runs)
├─ workshop-demo                   (class demos)
└─ research-experiments            (exploration)
```

### Naming Rules (LangSmith)

- Alphanumeric characters, hyphens, underscores
- No spaces
- Max 255 characters
- Example: `my-project-name` ✅
- Example: `MyProject` ✅
- Example: `my project name` ❌ (spaces not allowed)

---

## 🔄 Changing Projects

### During Development

```powershell
# Current project
$env:LANGSMITH_PROJECT = "development"
streamlit run app.py

# Switch to testing
$env:LANGSMITH_PROJECT = "testing"
streamlit run app.py

# Back to default
$env:LANGSMITH_PROJECT = "multi-agent-observability-demo"
streamlit run app.py
```

### View Current Project in App

The app displays current project:
- **On-screen:** "📋 Project" metric shows project name
- **In LangSmith:** Traces appear under that project name

---

## 📊 Managing Multiple Projects in LangSmith

### Create New Project

1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Click **"Projects"** (top left)
3. Click **"Create Project"**
4. Enter project name (matches `LANGSMITH_PROJECT`)
5. Set visibility (Private/Public)
6. Save

### Switch Project in Dashboard

1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Click **"Projects"** dropdown
3. Select desired project
4. Traces appear for that project

### Delete Project

1. Go to Projects
2. Click project settings ⚙️
3. Click "Delete"
4. Confirm

---

## 💡 Best Practices

### 1. Use Separate Projects for Environments

```
Development → "dev-agents"
Testing     → "test-agents"
Production  → "prod-agents"
```

Easier to:
- Monitor production separately
- Not mix test data with production
- Set different alert levels

### 2. Use Descriptive Names

```
✅ Good:
- multi-agent-research
- langchain-tutorial
- customer-support-bot

❌ Bad:
- test
- demo
- agent1
```

### 3. Keep Related Projects Together

```
✅ Organized:
- app-users-flow
- app-search-flow
- app-payment-flow

❌ Confusing:
- flow-1
- flow-2
- flow-3
```

---

## 🔍 Finding Your Project Name

### In LangSmith Dashboard

1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Current project shown in top-left dropdown
3. Click dropdown to see all projects
4. Use that name for `LANGSMITH_PROJECT`

### In Environment

```powershell
# Check current setting
echo $env:LANGSMITH_PROJECT

# If empty, default is used:
# "multi-agent-observability-demo"
```

### In App Output

When you run the demo:
- Streamlit shows "📋 Project: your-project-name"
- Traces sent to that project
- Check LangSmith dashboard to verify

---

## ⚡ Quick Reference

### Set Custom Project (PowerShell)

```powershell
$env:LANGSMITH_PROJECT = "my-project"
streamlit run app.py
```

### View Current Project

```powershell
echo $env:LANGSMITH_PROJECT
```

### Use Default Project

```powershell
# Don't set LANGSMITH_PROJECT
# Will use: "multi-agent-observability-demo"
streamlit run app.py
```

### Change Project Mid-Session

```powershell
# Stop current app (Ctrl+C)

# Change project
$env:LANGSMITH_PROJECT = "new-project"

# Restart
streamlit run app.py
```

---

## 🎯 Common Scenarios

### Scenario 1: Development Workflow

```powershell
# Daily development
$env:LANGSMITH_PROJECT = "development"
streamlit run app.py

# Before committing
$env:LANGSMITH_PROJECT = "testing"
streamlit run app.py

# Production check
$env:LANGSMITH_PROJECT = "production"
streamlit run app.py
```

### Scenario 2: Teaching/Demo

```powershell
# Class demo
$env:LANGSMITH_PROJECT = "class-demo-2024"
streamlit run app.py

# Student A project
$env:LANGSMITH_PROJECT = "student-a-project"
streamlit run app.py

# Student B project
$env:LANGSMITH_PROJECT = "student-b-project"
streamlit run app.py
```

### Scenario 3: Multi-Tenant SaaS

```powershell
# Customer 1
$env:LANGSMITH_PROJECT = "customer-acme"
streamlit run app.py

# Customer 2
$env:LANGSMITH_PROJECT = "customer-tech-corp"
streamlit run app.py

# Internal testing
$env:LANGSMITH_PROJECT = "internal-qa"
streamlit run app.py
```

---

## 📈 Project Analytics

Each project shows:
- Total traces count
- Success/failure rate
- Average latency
- Token usage trends
- Cost breakdown
- Error frequency
- Most used agents
- Tool usage stats

Compare projects to see:
- Which runs are faster
- Which use fewer tokens
- Which have higher error rates
- Cost per project

---

## 🔒 Privacy & Sharing

### Default: Private

- Only you can see traces
- Not shared by default
- Free tier included

### Share Project

1. Go to project settings ⚙️
2. Click "Sharing"
3. Generate share link
4. Share with team
5. Recipients can view (not edit)

### Make Public

1. Project settings
2. Set to "Public"
3. Anyone with link can view
4. Good for portfolios/demos

---

## ✅ Verification Checklist

After setting project name:

- [ ] Set `LANGSMITH_PROJECT` environment variable
- [ ] Restarted PowerShell / Streamlit
- [ ] App shows correct project name
- [ ] Run a demo task
- [ ] Check LangSmith dashboard
- [ ] Traces appear in correct project
- [ ] Metrics updating in real-time

---

## 🆘 Troubleshooting

### "Traces going to wrong project"

```powershell
# Verify environment variable
echo $env:LANGSMITH_PROJECT

# Should show your project name
# If empty, restart PowerShell
```

### "Project name not showing in app"

```powershell
# Restart Streamlit (Ctrl+C and re-run)
# Environment variables load at startup
streamlit run app.py
```

### "Can't find my project in LangSmith"

1. Check project name spelling (case-sensitive)
2. Go to LangSmith Projects list
3. Project may be in different organization
4. Check you're in correct LangSmith account

### "Created project but no traces"

1. Verify `LANGSMITH_API_KEY` is set correctly
2. Check `LANGSMITH_TRACING = "true"`
3. Ensure project name matches exactly
4. Run a demo task
5. Wait a few seconds (API lag)
6. Refresh LangSmith dashboard

---

## 📚 Related Documentation

- [LangSmith Docs](https://docs.smith.langchain.com)
- [LANGSMITH_SETUP.md](LANGSMITH_SETUP.md) - Complete setup guide
- [QUICKSTART.md](QUICKSTART.md) - Quick start
- [README.md](README.md) - Project overview

---

**Happy Organizing! 📋**
