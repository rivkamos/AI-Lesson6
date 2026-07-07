"""
Multi-Agent System with LangSmith Observability Demo

This module demonstrates:
- Multiple specialized agents collaborating
- LangSmith tracing and monitoring
- Clean code architecture with single responsibility
- Real-time agent coordination
"""

import streamlit as st
import os
from typing import Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langchain_core.tools import tool
from langsmith import traceable
from utils.claude_utils import estimate_tokens

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Initialize LangSmith for observability
os.environ.setdefault("LANGSMITH_API_KEY", os.getenv("LANGSMITH_API_KEY", ""))
os.environ.setdefault("LANGSMITH_TRACING", "true")

# Set LangSmith project name
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT", "multi-agent-observability-demo")
os.environ["LANGSMITH_PROJECT"] = LANGSMITH_PROJECT

# Verify LangSmith setup
LANGSMITH_ENABLED = bool(os.getenv("LANGSMITH_API_KEY"))


# Tool definitions for agents
@tool
def search_knowledge_base(query: str) -> str:
    """Search the knowledge base for information."""
    return f"📚 Search results for '{query}': Information found about {query}"


@tool
def analyze_data(data: str) -> str:
    """Analyze provided data and extract insights."""
    return f"📊 Analysis complete: Data analysis reveals key patterns in {data}"


@tool
def generate_report(topic: str) -> str:
    """Generate a comprehensive report on a topic."""
    return f"📄 Report generated: Comprehensive report on {topic} is ready"


@tool
def validate_information(info: str) -> str:
    """Validate information for accuracy and consistency."""
    return f"✓ Validation: Information about {info} has been validated"


TOOLS = {
    "search_knowledge_base": search_knowledge_base,
    "analyze_data": analyze_data,
    "generate_report": generate_report,
    "validate_information": validate_information,
}


class Agent:
    """Represents a single agent in the multi-agent system.

    Each agent has:
    - A specific name and role (expertise area)
    - A set of specialized tools
    - Memory of past interactions

    All operations are traced to LangSmith for observability.
    """

    def __init__(self, name: str, role: str, tools: dict[str, Any]):
        self.name = name
        self.role = role
        self.tools = tools
        self.memory: list[BaseMessage] = []

    @traceable(name="agent:reasoning")
    def reason(self, task: str) -> str:
        """Agent reasons about the task and decides actions."""
        system_prompt = f"""You are {self.name}, a {self.role}.
Your goal is to complete tasks using your available tools.
Available tools: {', '.join(self.tools.keys())}

Provide your reasoning in Hebrew.
Be concise and task-focused."""

        messages = [HumanMessage(content=system_prompt + "\n\nTask: " + task)]
        self.memory.extend(messages)

        response = llm.invoke(messages)
        self.memory.append(AIMessage(content=response.content))

        return response.content

    @traceable(name="agent:tool_execution")
    def execute_action(self, action: str, tool_input: str) -> str:
        """Execute a tool action."""
        if action.lower() in self.tools:
            tool_func = self.tools[action.lower()]
            result = tool_func.invoke({"query": tool_input} if "query" in tool_func.description else {"data": tool_input})
            return str(result)
        return f"Tool '{action}' not found"

    def clear_memory(self):
        """Clear agent memory."""
        self.memory = []


class MultiAgentSystem:
    """Coordinates multiple specialized agents to solve complex tasks.

    The system:
    - Initializes agents with different roles (Researcher, Analyst, Reporter)
    - Executes tasks by iterating through agents
    - Tracks all operations for observability
    - Maintains conversation log for transparency

    All operations are traced to LangSmith:
    - agent:reasoning - agent thinking
    - agent:tool_execution - tool calls
    - system:task_execution - overall task execution
    """

    def __init__(self):
        self.agents = self._initialize_agents()
        self.conversation_log: list[dict] = []

    def _initialize_agents(self) -> dict[str, Agent]:
        """Initialize agents with different roles."""
        return {
            "researcher": Agent(
                name="🔍 Research Agent",
                role="information researcher",
                tools={
                    "search_knowledge_base": search_knowledge_base,
                    "validate_information": validate_information,
                }
            ),
            "analyst": Agent(
                name="📊 Analysis Agent",
                role="data analyst",
                tools={
                    "analyze_data": analyze_data,
                    "search_knowledge_base": search_knowledge_base,
                }
            ),
            "reporter": Agent(
                name="📝 Report Agent",
                role="report generator",
                tools={
                    "generate_report": generate_report,
                    "validate_information": validate_information,
                }
            ),
        }

    @traceable(name="system:task_execution")
    def execute_task(self, task: str, max_iterations: int = 3) -> str:
        """Execute task using multiple agents."""
        result = ""

        for iteration in range(max_iterations):
            for agent_name, agent in self.agents.items():
                reasoning = agent.reason(task)
                result += f"\n[{agent.name}]\n{reasoning}\n"

                # Log to conversation
                self.conversation_log.append({
                    "agent": agent.name,
                    "role": agent.role,
                    "reasoning": reasoning,
                    "iteration": iteration + 1
                })

                if "complete" in reasoning.lower() or "done" in reasoning.lower():
                    return result

        return result

    def clear_memory(self):
        """Clear all agents' memory."""
        for agent in self.agents.values():
            agent.clear_memory()
        self.conversation_log = []

    def get_statistics(self) -> dict:
        """Get system statistics."""
        total_messages = sum(len(agent.memory) for agent in self.agents.values())
        return {
            "agents_count": len(self.agents),
            "total_messages": total_messages,
            "conversation_entries": len(self.conversation_log),
        }


def show_multi_agent_demo():
    """Display multi-agent system demo."""
    st.markdown("# 🤝 מערכת סוכנים מרובים עם LangSmith")

    # API key validation
    if not os.getenv("GOOGLE_API_KEY"):
        st.error("❌ משתנה סביבה GOOGLE_API_KEY לא מוגדר!")
        st.info("הגדר את API key ב PowerShell:")
        st.code('$env:GOOGLE_API_KEY = "your-key-here"')
        return

    st.success("✅ API Key זוהה")

    st.markdown("""
    ### מה זה מערכת סוכנים מרובים?

    מערכת שבה **כמה סוכנים שונים** עובדים יחד:
    - כל סוכן בעל **תפקיד ייחודי** (חוקר, אנליסט, כותב דוחות)
    - סוכנים **שיתפו מידע** ויעבדו יחד
    - **LangSmith** עוקב אחרי כל פעולה לשקיפות מלאה

    ### זה כמו צוות:
    - 🔍 החוקר מחפש מידע
    - 📊 האנליסט מנתח אותו
    - 📝 הכותב יוצר דוח
    """)

    # Initialize session state
    if "multi_agent_system" not in st.session_state:
        st.session_state.multi_agent_system = MultiAgentSystem()
    if "mas_history" not in st.session_state:
        st.session_state.mas_history = []

    system = st.session_state.multi_agent_system

    # Sidebar - System info
    with st.sidebar:
        st.markdown("### 📊 מצב המערכת")
        stats = system.get_statistics()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("🤖 סוכנים", stats["agents_count"])
        with col2:
            st.metric("💬 הודעות", stats["total_messages"])

        st.metric("📝 רשומות שיחה", stats["conversation_entries"])

        # Agent status
        st.markdown("### 🤖 סוכנים בפעולה")
        for name, agent in system.agents.items():
            status = "✅ מוכן" if agent.memory else "⏳ במצב המתנה"
            st.caption(f"{agent.name}: {status}")

        # Clear button
        if st.button("🗑️ נקה מערכת"):
            system.clear_memory()
            st.session_state.mas_history = []
            st.rerun()

    # Main interface
    st.markdown("### 💭 תן משימה לסוכנים")

    col1, col2 = st.columns([3, 1])
    with col1:
        task_input = st.text_input(
            "הזן משימה:",
            placeholder="למשל, 'נתח את טרנדי השוק לשנת 2024'",
            key="multi_agent_task"
        )
    with col2:
        execute_button = st.button("▶️ הפעל", use_container_width=True)

    if execute_button and task_input:
        try:
            if not os.getenv("GOOGLE_API_KEY"):
                st.error("❌ שגיאה: משתנה סביבה GOOGLE_API_KEY לא מוגדר")
                st.stop()

            with st.status("🤝 סוכנים עובדים...", expanded=True) as status:
                # Execute task with tracing
                result = system.execute_task(task_input, max_iterations=3)

                # Display agent conversations
                st.markdown("### 🔄 שלבי ביצוע:")

                iterations_data = {}
                for entry in system.conversation_log:
                    iter_num = entry["iteration"]
                    if iter_num not in iterations_data:
                        iterations_data[iter_num] = []
                    iterations_data[iter_num].append(entry)

                for iteration, entries in sorted(iterations_data.items()):
                    with st.expander(f"**איטרציה {iteration}**", expanded=(iteration == 1)):
                        for entry in entries:
                            st.markdown(f"#### {entry['agent']}")
                            st.markdown(f"תפקיד: {entry['role']}")
                            st.markdown(f"```\n{entry['reasoning']}\n```")

                # Add to history
                st.session_state.mas_history.append({
                    "task": task_input,
                    "result": result,
                    "agent_count": len(system.agents)
                })

                status.update(label="✅ סוכנים סיימו", state="complete")

        except Exception as e:
            st.error(f"❌ שגיאה: {str(e)}")
            st.write(f"סוג שגיאה: {type(e).__name__}")

    # Display agent details
    st.markdown("---")
    st.markdown("### 👥 פרטי סוכנים")

    for agent_name, agent in system.agents.items():
        with st.expander(f"{agent.name} - {agent.role}"):
            st.markdown(f"**כלים זמינים:**")
            for tool_name in agent.tools.keys():
                st.caption(f"- {tool_name}")

            if agent.memory:
                st.markdown(f"**הודעות בזיכרון:** {len(agent.memory)}")

    # LangSmith observability section
    st.markdown("---")
    st.markdown("### 🔍 LangSmith Observability")

    if LANGSMITH_ENABLED:
        st.success("✅ LangSmith ENABLED - All operations are traced")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("📊 Tracing", "ACTIVE")

        with col2:
            st.metric("🔗 Traces", "Real-time")

        with col3:
            st.metric("📈 Dashboard", "smith.langchain.com")

        with col4:
            st.metric("📋 Project", LANGSMITH_PROJECT)

        st.info(f"""
        **What's Being Traced:**
        - 🧠 Agent Reasoning - How agents think
        - 🛠️ Tool Execution - Tool calls & results
        - ⏱️ Performance - Duration & latency
        - 💰 Costs - Token usage & pricing
        - 🔗 Dependencies - Call hierarchy

        **Access Your Traces:**
        1. Go to [smith.langchain.com](https://smith.langchain.com)
        2. Open project: **"{LANGSMITH_PROJECT}"**
        3. Filter by agent name or tool
        4. Click traces to see details

        **Traces sent to project:** `{LANGSMITH_PROJECT}`
        """)

        with st.expander("📊 Trace Details"):
            st.markdown("""
            **Each trace contains:**
            - Input parameters
            - Output/result
            - Execution time (ms)
            - Tokens used (input + output)
            - Estimated cost
            - Child traces (tool calls)
            - Error info (if failed)

            **Filter Options:**
            - By agent name
            - By tool type
            - By status (success/error)
            - By date range
            - By duration
            """)

    else:
        st.warning("⚠️ LangSmith NOT ENABLED - Traces won't be saved")

        st.info("""
        **To Enable LangSmith:**

        1. **Sign up (free):** https://smith.langchain.com
        2. **Get API key:** Profile → API Keys → Create
        3. **Set environment variables (PowerShell):**
        ```powershell
        $env:LANGSMITH_API_KEY = "your-api-key"
        $env:LANGSMITH_PROJECT = "your-project-name"
        ```
        4. **Restart this app**

        Then all agent operations will be traced to your project automatically!

        **Default project:** `multi-agent-observability-demo`
        (If you don't set LANGSMITH_PROJECT, traces go here)
        """)

    # History
    if st.session_state.mas_history:
        st.markdown("---")
        st.markdown("### 📋 היסטוריית משימות")
        for i, record in enumerate(st.session_state.mas_history, 1):
            with st.expander(f"משימה {i}: {record['task'][:40]}..."):
                st.markdown(f"**משימה:**\n{record['task']}")
                st.markdown(f"**מספר סוכנים:** {record['agent_count']}")
                with st.expander("הצג תוצאות מלאות"):
                    st.code(record["result"], language="text")
