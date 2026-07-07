import streamlit as st
from pathlib import Path

# Set page config
st.set_page_config(
    page_title="LangSmith Observability Demo",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 1em;
    }
    .section-header {
        font-size: 1.5em;
        font-weight: bold;
        margin-top: 1.5em;
        margin-bottom: 0.5em;
    }
</style>
""", unsafe_allow_html=True)

# Create pages directory if it doesn't exist
pages_dir = Path(__file__).parent / "pages"
pages_dir.mkdir(exist_ok=True)

# Navigation
st.sidebar.title("🔍 LangSmith Observability")
st.sidebar.markdown("---")

page_options = {
    "🏠 בית": "home",
    "🔄 הדגמת ReAct Loop": "01_react_loop",
    "🛠️ הדגמת קריאת כלים": "02_tool_calling",
    "💾 זיכרון לטווח קצר": "03_short_term_memory",
    "🧠 זיכרון לטווח ארוך": "04_long_term_memory",
    "🤝 סוכנים מרובים + LangSmith": "05_multi_agent_observability",
}

selected_page = st.sidebar.radio("בחר הדגמה:", list(page_options.keys()))

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🔍 About LangSmith

Complete observability platform for LLM applications and AI agents.

**Key Features Demonstrated:**
- 📊 Agent Tracing & Monitoring
- 🔗 Chain of Thought Visualization
- 📈 Performance Metrics
- 🛠️ Tool Execution Tracking
- 💾 Conversation History

**API:** Google Gemini 2.5 Flash
**Tracing:** LangSmith
""")

# Load and display the selected page
if selected_page == "🏠 בית":
    st.markdown('<div class="main-header">🔍 LangSmith Observability Platform</div>', unsafe_allow_html=True)

    st.markdown("""
    ## Complete AI Agent Observability Demo

    This interactive system demonstrates **LangSmith** tracing and monitoring for AI agents and LLM applications:

    ### 📚 What You'll Learn

    **📊 Page 1: ReAct Loop with Tracing**
    - See agent reasoning step-by-step
    - Watch Thought → Action → Observation cycle
    - **LangSmith tracks:** Each reasoning step and tool call

    **🔧 Page 2: Tool Calling & Decisions**
    - Observe how agents choose tools
    - Real-time tool execution visualization
    - **LangSmith tracks:** Tool selection reasoning and execution

    **💬 Page 3: Short-Term Memory**
    - Multi-turn conversations with full context
    - Real-time token counting
    - **LangSmith tracks:** Context growth and message history

    **🧠 Page 4: Long-Term Memory**
    - Persistent learning across sessions
    - Automatic fact extraction
    - **LangSmith tracks:** Memory operations and retrieval

    **🤝 Page 5: Multi-Agent Systems (Primary Demo)**
    - Multiple specialized agents collaborate
    - Real-time inter-agent communication
    - **LangSmith tracks:** Complete agent orchestration and coordination

    ### 🚀 Getting Started

    1. **Set up LangSmith** (Recommended)
       - Sign up at [smith.langchain.com](https://smith.langchain.com)
       - Get your API key from dashboard
       - Set: `$env:LANGSMITH_API_KEY = "your-key"`

    2. **Set up Google Gemini API**
       - Get key from [Google AI Studio](https://aistudio.google.com)
       - Set: `$env:GOOGLE_API_KEY = "your-key"`

    3. **Select a demo** from the sidebar
    4. **View traces** in real-time on LangSmith dashboard

    ---

    ### 📊 What Gets Traced

    Every operation is traced by LangSmith:
    - ✅ Agent reasoning and decisions
    - ✅ Tool calls and execution
    - ✅ Token usage and costs
    - ✅ Latency and performance
    - ✅ Error tracking and debugging

    Visit your [LangSmith Project](https://smith.langchain.com) to see all traces in real-time!
    """)

elif selected_page == "🔄 הדגמת ReAct Loop":
    import importlib
    react_module = importlib.import_module('pages.01_react_loop')
    react_module.show_react_demo()

elif selected_page == "🛠️ הדגמת קריאת כלים":
    import importlib
    tool_module = importlib.import_module('pages.02_tool_calling')
    tool_module.show_tool_calling_demo()

elif selected_page == "💾 זיכרון לטווח קצר":
    import importlib
    stm_module = importlib.import_module('pages.03_short_term_memory')
    stm_module.show_short_term_memory_demo()

elif selected_page == "🧠 זיכרון לטווח ארוך":
    import importlib
    ltm_module = importlib.import_module('pages.04_long_term_memory')
    ltm_module.show_long_term_memory_demo()

elif selected_page == "🤝 סוכנים מרובים + LangSmith":
    import importlib
    mas_module = importlib.import_module('pages.05_multi_agent_observability')
    mas_module.show_multi_agent_demo()
