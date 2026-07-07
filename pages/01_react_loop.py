import streamlit as st
import time
import re
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
import os

# Initialize Gemini via LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Simple tool functions
def analyze(query: str) -> str:
    """Analyze information"""
    return f"Analysis: {query} - Key insights identified"

def plan(task: str) -> str:
    """Create a plan"""
    return f"Plan created for: {task} - Steps outlined"

def search(query: str) -> str:
    """Search for information"""
    return f"Search results for '{query}': Relevant information gathered"

# Tool mapping
TOOLS = {
    "analyze": analyze,
    "plan": plan,
    "search": search
}

def execute_tool(tool_name: str, tool_input: str) -> str:
    """Execute a tool"""
    if tool_name in TOOLS:
        return TOOLS[tool_name](tool_input)
    return f"Unknown tool: {tool_name}"

def run_react_loop(user_task: str, max_iterations: int = 5) -> str:
    """Run ReAct loop manually"""
    system_prompt = """You are a ReAct agent that solves tasks step by step.

For EACH iteration, provide:
Thought: [Your reasoning]
Action: [Tool to use: analyze, plan, or search]
Action Input: [The input for the tool]
Observation: [Result from the tool]

Then continue to the next cycle.
When done, write:
Final Answer: [Your complete solution]

Available tools: analyze, plan, search

Respond in Hebrew."""

    messages: list[BaseMessage] = [HumanMessage(content=system_prompt + "\n\nTask: " + user_task)]
    full_response = ""

    for iteration in range(max_iterations):
        # Get LLM response
        response = llm.invoke(messages)
        assistant_message = response.content
        full_response += assistant_message + "\n"

        messages.append(AIMessage(content=assistant_message))

        # Check if done
        if "Final Answer:" in assistant_message:
            break

        # Parse action and execute tool
        action_match = re.search(r"Action:\s*(\w+)", assistant_message)
        action_input_match = re.search(r"Action Input:\s*(.+?)(?=\n|$)", assistant_message)

        if action_match and action_input_match:
            tool_name = action_match.group(1).lower()
            tool_input = action_input_match.group(1).strip()

            # Execute tool
            observation = execute_tool(tool_name, tool_input)
            observation_msg = f"Observation: {observation}"

            messages.append(HumanMessage(content=observation_msg))
            full_response += observation_msg + "\n"

    return full_response

def show_react_demo():
    st.markdown("# 🔄 הדגמת ReAct Loop")

    # Debug: Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        st.error("❌ משתנה סביבה GOOGLE_API_KEY לא מוגדר!")
        st.info("הגדר את API key ב PowerShell:")
        st.code('$env:GOOGLE_API_KEY = "your-key-here"')
        return

    st.success("✅ API Key זוהה")

    st.markdown("""
    הדגמה זו מראה את דפוס **ReAct**: **חשיבה** + **פעולה**

    הסוכן יעשה:
    1. **חשיבה** על הבעיה
    2. **פעולה** - שימוש בכלים
    3. **תצפית** - ראיית התוצאות
    4. חזור על עד להשלמה
    """)

    # Initialize session state
    if "react_history" not in st.session_state:
        st.session_state.react_history = []
    if "react_steps" not in st.session_state:
        st.session_state.react_steps = []

    # Task input
    col1, col2 = st.columns([3, 1])
    with col1:
        user_task = st.text_input(
            "הזן משימה לסוכן:",
            placeholder="למשל, 'תכנן טיול סוף שבוע לפריז עבור 3 אנשים'",
            key="react_task"
        )
    with col2:
        run_button = st.button("🚀 הפעל סוכן", use_container_width=True)

    if run_button and user_task:
        st.session_state.react_steps = []

        try:
            if not os.getenv("GOOGLE_API_KEY"):
                st.error("❌ שגיאה: משתנה סביבה GOOGLE_API_KEY לא מוגדר")
                st.stop()

            with st.status("🤖 סוכן חושב...", expanded=True) as status:
                # Run ReAct loop
                full_response = run_react_loop(user_task, max_iterations=5)

                # Display iterations from intermediate steps
                st.markdown("### 🔄 שלבי ReAct:")

                # Parse the response to show thinking iterations
                iterations = full_response.split("Thought:")

                for i, iteration in enumerate(iterations[1:], 1):  # Skip first empty split
                    with st.expander(f"**שלב {i}** - איטרציה", expanded=(i <= 2)):
                        lines = iteration.split("\n")

                        # Extract thought
                        thought = ""
                        action = ""
                        observation = ""

                        thought_text = lines[0].strip() if lines else ""
                        if thought_text:
                            st.markdown(f"💭 **חשיבה:**\n{thought_text}")

                        # Extract action
                        for line in lines:
                            if line.startswith("Action:"):
                                action = line.replace("Action:", "").strip()
                                st.markdown(f"⚙️ **פעולה:**\n```\n{action}\n```")
                            elif line.startswith("Observation:"):
                                observation = line.replace("Observation:", "").strip()
                                st.markdown(f"👀 **תצפית:**\n{observation}")

                # Store in history
                st.session_state.react_history.append({"role": "user", "content": f"Task: {user_task}"})
                st.session_state.react_history.append({"role": "assistant", "content": full_response})

                status.update(label="✅ סוכן סיים", state="complete")
        except Exception as e:
            st.error(f"❌ שגיאה: {str(e)}")
            st.write(f"סוג שגיאה: {type(e).__name__}")

        # Display final answer
        st.markdown("---")
        if "Final Answer:" in full_response:
            final_idx = full_response.find("Final Answer:")
            final_answer = full_response[final_idx + 13:].strip()
            st.success(f"✨ **תשובה סופית:**\n\n{final_answer}")
        else:
            st.info(f"📝 תגובת סוכן:\n\n{full_response}")

    # Display history
    if st.session_state.react_history:
        st.markdown("---")
        st.markdown("### 📋 היסטוריית שיחה")
        for i, msg in enumerate(st.session_state.react_history):
            role = "👤 משתמש" if msg["role"] == "user" else "🤖 סוכן"
            with st.expander(f"{role} - שלב {i//2 + 1}"):
                # Extract task from user message
                if msg["role"] == "user":
                    content = msg["content"].replace("Task: ", "")
                else:
                    content = msg["content"]
                st.markdown(content)

        # Clear history button
        if st.button("🗑️ נקה היסטוריה"):
            st.session_state.react_history = []
            st.session_state.react_steps = []
            st.rerun()
