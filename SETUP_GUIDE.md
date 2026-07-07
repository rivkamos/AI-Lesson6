# 🚀 Setup & Execution Guide

## Quick Setup (5 minutes)

### Step 1: Prerequisites Check
```bash
# Check Python version (need 3.8+)
python --version

# Check if pip is installed
pip --version
```

### Step 2: Install Dependencies
```bash
# Navigate to project directory
cd demo

# Create and activate virtual environment
# Windows:
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux:
python -m venv venv
source venv/bin/activate

# Install all packages
pip install -r requirements.txt
```

### Step 3: Configure API Key
```bash
# Create .env file from template
copy .env.example .env

# Edit .env and add your Anthropic API key
# Use notepad or your favorite editor:
notepad .env
```

Inside `.env`, add your API key:
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

### Step 4: Run the App
```bash
streamlit run app.py
```

The app opens automatically at: `http://localhost:8501`

---

## Step-by-Step Details

### Getting an Anthropic API Key

1. Go to: https://console.anthropic.com/
2. Sign up or log in
3. Go to "API Keys" section
4. Click "Create Key"
5. Copy the key (starts with `sk-ant-...`)
6. Paste into your `.env` file

### Virtual Environment (Why?)
- Isolates project dependencies
- Prevents version conflicts
- Easy to delete/reset
- Industry standard practice

**Creating virtual environment:**

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal.

### Installing Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- **streamlit** - Web UI framework
- **anthropic** - Claude API client
- **fastapi** - Backend framework (optional, for streaming)
- **uvicorn** - ASGI server
- **python-dotenv** - Environment variable loader
- **pydantic** - Data validation

### Running the Application

```bash
streamlit run app.py
```

**Expected output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.x:8501
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'streamlit'"

**Solution:** Ensure virtual environment is activated and dependencies installed
```bash
# Activate virtual environment
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### "ANTHROPIC_API_KEY not found"

**Solution:** Ensure `.env` file exists with correct API key
```bash
# Check if .env exists
dir .env  # Windows
ls -la .env  # macOS/Linux

# If not exists, create it:
copy .env.example .env

# Edit and add your key
notepad .env  # Windows
nano .env  # macOS/Linux
```

### "Port 8501 already in use"

**Solution:** Use a different port
```bash
streamlit run app.py --server.port 8502
```

### "API rate limit exceeded"

**Solution:** Wait a moment and try again. Check your Anthropic account for usage.

### App won't connect to Claude API

**Solution:** Check your internet connection and API key validity
```bash
# Test API connection (Linux/macOS)
curl -X POST https://api.anthropic.com/v1/messages \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-opus-4-1","messages":[{"role":"user","content":"hi"}]}'
```

---

## Development Workflow

### Making Changes

1. Edit files (they auto-reload)
2. Save the file
3. Streamlit automatically reruns
4. Test the change in browser

### Using Debug Mode

Add to any page:
```python
if st.checkbox("Debug mode"):
    st.write(st.session_state)
```

### Testing Individual Pages

Import and run a page directly:
```python
# In Python REPL
from pages.react_loop import show_react_demo
show_react_demo()
```

---

## Production Deployment

### Deploy to Streamlit Cloud

1. Push code to GitHub
2. Go to: https://share.streamlit.io/
3. Connect GitHub repository
4. Click "Deploy"

### Set Environment Variables in Streamlit Cloud

1. Go to "Settings" → "Secrets"
2. Add `ANTHROPIC_API_KEY = your_key_here`
3. Redeploy

### Deploy to Other Platforms

**Docker:**
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["streamlit", "run", "app.py"]
```

**Railway/Render/Heroku:** Follow their Python deployment guides

---

## Performance Optimization

### For Large Contexts
```python
# In .streamlit/config.toml
[client]
showErrorDetails = true
maxCachedMessageSize = 2  # MB

[logger]
level = "warning"  # Reduce logging
```

### Cache Results
```python
@st.cache_data(ttl=3600)
def expensive_operation():
    return result
```

### Use Session State Efficiently
```python
if "data" not in st.session_state:
    st.session_state.data = expensive_computation()
```

---

## Monitoring & Logs

### View Streamlit Logs
```bash
# Windows
type %APPDATA%\.streamlit\logs\*.log

# macOS/Linux
cat ~/.streamlit/logs/*.log
```

### API Usage Tracking

Visit: https://console.anthropic.com/ → "Usage"

Monitor:
- Requests per minute
- Tokens used
- Error rates
- Cost

---

## Resetting Everything

If you want a fresh start:

```bash
# Deactivate virtual environment
deactivate

# Delete virtual environment
rmdir /s venv  # Windows
rm -rf venv  # macOS/Linux

# Delete local files
del agent_memory.json  # Windows
rm agent_memory.json  # macOS/Linux

# Start over
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
streamlit run app.py
```

---

## Next Steps

1. ✅ Run the app successfully
2. 📚 Explore each demo page
3. 🔧 Customize tools and prompts
4. 🎓 Use in your lecture
5. 🚀 Deploy to the cloud

Happy teaching! 🎉
