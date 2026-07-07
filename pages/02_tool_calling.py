import streamlit as st
import json
from typing import Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from langchain_core.tools import tool
from pydantic import BaseModel, Field
import os


# Initialize Gemini via LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)


# Define tool input schemas using Pydantic
class SearchWebInput(BaseModel):
    """Input schema for web search"""
    query: str = Field(description="The search query")


class GetWeatherInput(BaseModel):
    """Input schema for weather lookup"""
    location: str = Field(description="City name or location")


class SaveNoteInput(BaseModel):
    """Input schema for saving notes"""
    title: str = Field(description="Note title")
    content: str = Field(description="Note content")


# Define tools using @tool decorator
@tool
def search_web(query: str) -> str:
    """Search the web for information on a topic"""
    return f"Search results for '{query}':\n- Result 1: Information about {query}\n- Result 2: Details on {query}\n- Result 3: More facts about {query}"


@tool
def get_weather(location: str) -> str:
    """Get current weather for a location"""
    return f"Weather in {location}:\n- Temperature: 22°C\n- Conditions: Partly Cloudy\n- Humidity: 65%\n- Wind: 10 km/h"


@tool
def save_note(title: str, content: str) -> str:
    """Save an important note for future reference"""
    return f"✅ Note saved: '{title}' with {len(content)} characters"


# Tool list for display
TOOLS_INFO = [
    {
        "name": "search_web",
        "description": "Search the web for information on a topic",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "get_weather",
        "description": "Get current weather for a location",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name or location"
                }
            },
            "required": ["location"]
        }
    },
    {
        "name": "save_note",
        "description": "Save an important note for future reference",
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "Note title"
                },
                "content": {
                    "type": "string",
                    "description": "Note content"
                }
            },
            "required": ["title", "content"]
        }
    }
]


def run_tool_calling_agent(user_request: str) -> tuple[list, str]:
    """Run agent with native tool calling"""
    tool_calls_log = []

    # Define tools
    tools = [search_web, get_weather, save_note]

    # Create system prompt
    system_prompt = """You are an AI assistant with access to tools.
When the user asks you to do something, analyze what tools you need and use them.
Use the available tools to help fulfill the user's request.
Respond in Hebrew."""

    # Bind tools to LLM
    llm_with_tools = llm.bind_tools(tools)

    # Initialize messages
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_request)
    ]

    final_answer = ""

    for iteration in range(5):  # Max 5 iterations
        # Get LLM response
        response = llm_with_tools.invoke(messages)

        # Add assistant message to conversation
        messages.append(response)

        # Check if there are tool calls
        if not response.tool_calls:
            # No more tool calls, extract final answer
            final_answer = response.content
            break

        # Process each tool call
        for idx, tool_call in enumerate(response.tool_calls):
            tool_name = tool_call.get("name", "unknown")
            tool_input = tool_call.get("args", {})
            tool_call_id = tool_call.get("id") or f"call_{idx}"

            # Execute the tool
            if tool_name == "search_web":
                tool_output = search_web.invoke(tool_input)
            elif tool_name == "get_weather":
                tool_output = get_weather.invoke(tool_input)
            elif tool_name == "save_note":
                tool_output = save_note.invoke(tool_input)
            else:
                tool_output = "Tool not found"

            # Log the tool call
            tool_calls_log.append({
                "thinking": f"Using {tool_name} to process request",
                "tool": tool_name,
                "input": tool_input,
                "output": tool_output
            })

            # Add tool result to messages
            messages.append(
                ToolMessage(
                    content=tool_output,
                    tool_call_id=tool_call_id,
                    name=tool_name
                )
            )

    return tool_calls_log, final_answer

def show_tool_calling_demo():
    st.markdown("# 🛠️ הדגמת קריאת כלים")

    # Debug: Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        st.error("❌ משתנה סביבה GOOGLE_API_KEY לא מוגדר!")
        st.info("הגדר את API key ב PowerShell:")
        st.code('$env:GOOGLE_API_KEY = "your-key-here"')
        return

    st.success("✅ API Key זוהה")

    st.markdown("""
    צפה בסוכן מחליט איזה כלי להשתמש וביצוע.

    **כלים זמינים:**
    - 🔍 **search_web** - חפש מידע
    - 🌤️ **get_weather** - קבל נתוני מזג אוויר
    - 📝 **save_note** - שמור הערות חשובות
    """)

    # User request input
    user_request = st.text_input(
        "מה אתה רוצה שהסוכן יעשה?",
        placeholder="למשל, 'מה מזג האוויר בפריז ושמור אותו כהערה'",
        key="tool_request"
    )

    if st.button("🚀 עבד בקשה"):
        if user_request:
            try:
                if not os.getenv("GOOGLE_API_KEY"):
                    st.error("❌ שגיאה: משתנה סביבה GOOGLE_API_KEY לא מוגדר")
                    st.stop()

                with st.status("🤖 סוכן עובד...", expanded=True) as status:
                    tool_calls_log, final_answer = run_tool_calling_agent(user_request)
                    status.update(label="✅ הושלם", state="complete")

                # Display tool use steps
                st.markdown("---")
                st.markdown("### 🔧 יומן ביצוע כלים")

                if tool_calls_log:
                    for i, step in enumerate(tool_calls_log, 1):
                        with st.expander(f"**שלב {i}**: {step['tool']} 🔨", expanded=True):
                            col1, col2 = st.columns(2)

                            with col1:
                                st.markdown("**שם כלי:**")
                                st.code(step["tool"], language="text")
                                st.markdown("**פרמטרים קלט:**")
                                st.write(step["input"])

                            with col2:
                                st.markdown("**הנמקת סוכן:**")
                                st.info(step["thinking"])
                                st.markdown("**פלט כלי:**")
                                st.success(step["output"])
                else:
                    st.info("לא היו קריאות כלים")

                # Display final answer
                st.markdown("---")
                st.markdown("### 📝 תגובה סופית")
                st.success(final_answer if final_answer else "אין תגובה סופית")

            except Exception as e:
                st.error(f"❌ שגיאה: {str(e)}")
                st.write(f"סוג שגיאה: {type(e).__name__}")

        else:
            st.warning("בבקשה הזן בקשה")

    # Show available tools
    with st.expander("📚 הצג כלים זמינים"):
        for tool_info in TOOLS_INFO:
            st.markdown(f"**{tool_info['name']}**")
            st.caption(tool_info['description'])
            st.write(tool_info['input_schema'])
