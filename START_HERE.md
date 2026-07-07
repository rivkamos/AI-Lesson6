# 🎯 START HERE - AI Agent Demo System

Welcome! This guide will get you running in minutes.

---

## ⚡ Quick Start (5 minutes)

### 1. Install Dependencies
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set Up API Key
```bash
copy .env.example .env
# Edit .env and add your Anthropic API key
```

### 3. Run the App
```bash
streamlit run app.py
```

**Done!** 🎉 App opens at `http://localhost:8501`

---

## 📚 Documentation Map

**Choose your path:**

### 👨‍💻 I'm a Developer
1. Read [README.md](README.md) - Project overview
2. Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) - Installation
3. Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Architecture
4. Explore source code in `pages/` and `utils/`

### 🎓 I'm Teaching This
1. Read [README.md](README.md) - What it does
2. Use [LECTURE_GUIDE.md](LECTURE_GUIDE.md) - Teaching plan
3. Print [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - For students
4. Follow the 4 demo pages

### 🎯 I'm Just Trying It Out
1. Run the app (see Quick Start above)
2. Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
3. Try each demo page
4. That's it!

---

## 📖 All Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [README.md](README.md) | Complete project guide | 10 min |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Installation & troubleshooting | 15 min |
| [LECTURE_GUIDE.md](LECTURE_GUIDE.md) | How to teach with this | 20 min |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | Quick facts (print for students) | 3 min |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Technical overview | 10 min |
| [START_HERE.md](START_HERE.md) | This file | 2 min |

---

## 🤔 Common Questions

### Q: Do I need anything else?
A: Just Python 3.8+ and an Anthropic API key. Get one free at https://console.anthropic.com/

### Q: Will this work offline?
A: No, it needs internet for Claude API. But you can modify to use a local model.

### Q: Can I customize the demos?
A: Yes! Everything is customizable. See PROJECT_SUMMARY.md

### Q: How much does this cost?
A: Depends on usage. Usually $0.30-1.50 per lecture. Check Anthropic pricing.

### Q: Can I deploy this?
A: Yes! Works on Streamlit Cloud, Docker, or any Python host.

---

## 🎯 What You'll See

### Home Page
Overview and links to all demos

### 4 Interactive Demo Pages
1. **ReAct Loop** - Agent reasoning step-by-step
2. **Tool Calling** - Agent tool selection
3. **Short-Term Memory** - Conversation context
4. **Long-Term Memory** - Persistent learning

---

## 🚀 First Time Using?

### Step 1: Start the App
```bash
streamlit run app.py
```

### Step 2: Try Each Demo
- ReAct: "Plan a trip to Paris"
- Tools: "What's the weather?"
- Short Memory: Ask 3 follow-up questions
- Long Memory: Refresh and ask what you said

### Step 3: Customize
- Change tasks
- Modify prompts
- Add tools
- See what happens!

---

## 🐛 Troubleshooting

### "ANTHROPIC_API_KEY not found"
```bash
# Check .env file exists
dir .env

# If not, create it:
copy .env.example .env

# Edit and add your key
notepad .env
```

### "ModuleNotFoundError"
```bash
# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### "Port 8501 already in use"
```bash
# Use different port
streamlit run app.py --server.port 8502
```

**More help:** See SETUP_GUIDE.md troubleshooting section

---

## 💡 Teaching Tips

If you're using this for a lecture:

1. **Before class:** Run through each demo once
2. **During class:** Show live examples, let students watch
3. **Interaction:** Ask "What tool would you use?"
4. **Hands-on:** Have students modify tasks/prompts
5. **Discussion:** Ask about differences between memory types

See [LECTURE_GUIDE.md](LECTURE_GUIDE.md) for full curriculum

---

## 🎓 Learning Path

### Understand Concepts (15 min)
1. Read QUICK_REFERENCE.md vocabulary section
2. Watch ReAct demo
3. Understand the 4 memory/pattern types

### See Implementation (15 min)
1. Try each demo page
2. Look at example tasks
3. Watch agent behavior

### Apply Knowledge (15 min)
1. Customize tasks
2. Modify system prompts
3. Try new scenarios

### Deep Dive (Optional)
1. Read source code in `pages/`
2. Modify prompts and test
3. Add new features

---

## 📂 Key Files to Know

```
demo/
├── app.py              ← Run this!
├── requirements.txt    ← Install this
├── .env.example        ← Copy and edit
├── README.md           ← Full guide
├── SETUP_GUIDE.md      ← Install help
├── LECTURE_GUIDE.md    ← Teaching guide
└── pages/
    ├── react_loop.py           ← Demo 1
    ├── tool_calling.py         ← Demo 2
    ├── short_term_memory.py    ← Demo 3
    └── long_term_memory.py     ← Demo 4
```

---

## ✅ Verify It Works

After starting the app:

- [ ] Home page loads
- [ ] Can navigate to all 4 demos
- [ ] ReAct demo responds to input
- [ ] Tool calling shows tool list
- [ ] Memory pages show memory contents
- [ ] No error messages

**All checked?** You're good to go! 🎉

---

## 🎯 Next Steps

### For Developers
→ Read [README.md](README.md) for architecture  
→ Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for details  
→ Explore `pages/` directory for implementation

### For Teachers
→ Read [LECTURE_GUIDE.md](LECTURE_GUIDE.md)  
→ Print [QUICK_REFERENCE.md](QUICK_REFERENCE.md)  
→ Try all demos before class

### For Students
→ Run the app and explore  
→ Print [QUICK_REFERENCE.md](QUICK_REFERENCE.md)  
→ Try the example tasks

---

## 🎉 You're All Set!

**Now:**
1. Open terminal in this directory
2. Run `streamlit run app.py`
3. Choose a demo
4. Start learning!

---

## 📞 Need Help?

### Installation Issues
→ [SETUP_GUIDE.md](SETUP_GUIDE.md) Troubleshooting section

### Teaching Questions
→ [LECTURE_GUIDE.md](LECTURE_GUIDE.md) Discussion section

### Technical Details
→ [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) Architecture

### Quick Facts
→ [QUICK_REFERENCE.md](QUICK_REFERENCE.md) Everything at a glance

---

**Ready? Let's go!** 🚀

```bash
streamlit run app.py
```
