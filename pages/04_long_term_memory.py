import streamlit as st
import json
from pathlib import Path
from datetime import datetime
import os

# Debug: Check imports work
try:
    import google.genai as genai
    st.write("✅ google.genai imported")
except Exception as e:
    st.error(f"❌ Failed to import google.genai: {e}")
    st.stop()

try:
    from utils.claude_utils import MODEL
    st.write(f"✅ MODEL loaded: {MODEL}")
except Exception as e:
    st.error(f"❌ Failed to import MODEL: {e}")
    st.stop()

# Initialize Gemini
try:
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key:
        client = genai.Client(api_key=api_key)
        st.write("✅ Gemini client initialized")
    else:
        st.error("❌ GOOGLE_API_KEY not set")
        st.stop()
except Exception as e:
    st.error(f"❌ Failed to initialize Gemini client: {e}")
    st.stop()

MEMORY_FILE = Path("agent_memory.json")

def load_memory():
    """Load long-term memory from file"""
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {"facts": [], "interactions": []}

def save_memory(memory):
    """Save long-term memory to file"""
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def extract_facts(text: str) -> list:
    """Extract important facts from agent reasoning"""
    facts = []
    lines = text.split("\n")
    for line in lines:
        if line.startswith("FACT:"):
            fact = line.replace("FACT:", "").strip()
            if fact:
                facts.append(fact)
    return facts

def show_long_term_memory_demo():
    st.markdown("# 🧠 הדגמת זיכרון לטווח ארוך")

    # Debug: Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        st.error("❌ משתנה סביבה GOOGLE_API_KEY לא מוגדר!")
        st.info("הגדר את API key ב PowerShell:")
        st.code('$env:GOOGLE_API_KEY = "your-key-here"')
        return

    st.success("✅ API Key זוהה")

    st.markdown("""
    הסוכן שומר עובדות חשובות בקובץ JSON שנמצא על פני הפעלות.
    בעת ההפעלה, הסוכן טוען זיכרונות קודמים באופן אוטומטי.

    **תובנה חיוני:** זיכרון לטווח ארוך שורד בין שיחות.
    הסוכן למד וצוברת ידע לאורך זמן.
    """)

    # Load persistent memory
    try:
        memory = load_memory()
        st.write(f"✅ זיכרון נטען: {len(memory.get('facts', []))} עובדות")
    except Exception as e:
        st.error(f"❌ שגיאה בטעינת זיכרון: {e}")
        return

    # Sidebar showing memory contents
    with st.sidebar:
        st.markdown("### 🧠 זיכרון קבוע")
        st.metric("📚 עובדות מאוחסנות", len(memory["facts"]))
        st.metric("💬 סך הכל אינטראקציות", len(memory["interactions"]))

        if memory["facts"]:
            st.markdown("**עובדות ידועות:**")
            for i, fact in enumerate(memory["facts"], 1):
                st.caption(f"{i}. {fact}")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 טען מחדש זיכרון"):
                st.rerun()

        with col2:
            if st.button("🗑️ נקה הכל"):
                memory = {"facts": [], "interactions": []}
                save_memory(memory)
                st.success("זיכרון נוקה!")
                st.rerun()

    # Initialize session state
    if "ltm_chat_history" not in st.session_state:
        st.session_state.ltm_chat_history = []

    st.markdown("### 💬 שיחה")

    # Display chat history
    for msg in st.session_state.ltm_chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User input
    user_input = st.chat_input("דבר עם הסוכן...")

    if user_input:
        try:
            if not os.getenv("GOOGLE_API_KEY"):
                st.error("❌ שגיאה: משתנה סביבה GOOGLE_API_KEY לא מוגדר")
                st.stop()

            # Add user message
            st.session_state.ltm_chat_history.append({
                "role": "user",
                "content": user_input
            })

            # Display user message
            with st.chat_message("user"):
                st.markdown(user_input)

            # Get agent response
            with st.chat_message("assistant"):
                with st.status("🤖 סוכן חושב וליומד..."):
                    # Build system prompt with known facts
                    facts_text = "\n".join([f"- {fact}" for fact in memory["facts"]])
                    system_prompt = f"""You are a helpful AI assistant with long-term memory.

KNOWN FACTS FROM PREVIOUS INTERACTIONS:
{facts_text if facts_text else "No facts learned yet."}

When you learn important new facts from the user, write them on a new line starting with "FACT:"
Example: FACT: The user works in software engineering

Use this format to teach yourself:
- FACT: [Important fact to remember]

Be helpful and conversational. Remember what you've learned!
Respond in Hebrew."""

                    # Convert messages format for Gemini
                    messages = []
                    for msg in st.session_state.ltm_chat_history:
                        messages.append(
                            genai.types.Content(
                                role="user" if msg["role"] == "user" else "model",
                                parts=[genai.types.Part(text=msg["content"])]
                            )
                        )

                    response = client.models.generate_content(
                        model=MODEL,
                        contents=messages,
                        config=genai.types.GenerateContentConfig(
                            system_instruction=system_prompt,
                            max_output_tokens=512
                        )
                    )
                    full_response = response.text

                    # Extract and save new facts
                    new_facts = extract_facts(full_response)
                    if new_facts:
                        for fact in new_facts:
                            if fact not in memory["facts"]:
                                memory["facts"].append(fact)
                        save_memory(memory)

                    # Clean response (remove FACT: lines for display)
                    display_response = "\n".join(
                        line for line in full_response.split("\n")
                        if not line.startswith("FACT:")
                    ).strip()

                    st.markdown(display_response)

            # Add assistant message
            st.session_state.ltm_chat_history.append({
                "role": "assistant",
                "content": full_response
            })

            # Record interaction
            memory["interactions"].append({
                "timestamp": datetime.now().isoformat(),
                "user": user_input,
                "agent": display_response,
                "facts_learned": new_facts
            })
            save_memory(memory)

            st.rerun()
        except Exception as e:
            st.error(f"❌ שגיאה: {str(e)}")
            st.write(f"סוג שגיאה: {type(e).__name__}")

    # Memory visualization
    st.markdown("---")
    st.markdown("### 📊 מצב זיכרון")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💭 עובדות זכורות", len(memory["facts"]))

    with col2:
        st.metric("💬 אינטראקציות", len(memory["interactions"]))

    with col3:
        if memory["interactions"]:
            latest = memory["interactions"][-1]
            st.metric("⏱️ אינטראקציה אחרונה", "זה עתה" if latest else "אף פעם")

    # Show memory file location
    st.info(f"💾 זיכרון מאוחסן ב: `{MEMORY_FILE.absolute()}`")

    # Memory explorer
    with st.expander("🔍 הצג זיכרון מלא (JSON)"):
        st.json(memory)

    # Recent interactions
    if memory["interactions"]:
        with st.expander("📋 אינטראקציות אחרונות"):
            for i, interaction in enumerate(reversed(memory["interactions"][-3:]), 1):
                st.markdown(f"**אינטראקציה {i}**")
                st.caption(interaction["timestamp"])
                st.markdown(f"👤 משתמש: {interaction['user'][:100]}...")
                st.markdown(f"🤖 סוכן: {interaction['agent'][:100]}...")
                if interaction["facts_learned"]:
                    st.success(f"✅ למד: {', '.join(interaction['facts_learned'][:2])}")
                st.divider()
