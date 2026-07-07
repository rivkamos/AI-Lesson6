import streamlit as st
import google.genai as genai
from utils.claude_utils import MODEL, estimate_tokens
import os

# Initialize Gemini
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def show_short_term_memory_demo():
    st.markdown("# 💾 הדגמת זיכרון לטווח קצר")

    # Debug: Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        st.error("❌ משתנה סביבה GOOGLE_API_KEY לא מוגדר!")
        st.info("הגדר את API key ב PowerShell:")
        st.code('$env:GOOGLE_API_KEY = "your-key-here"')
        return

    st.success("✅ API Key זוהה")

    st.markdown("""
    הסוכן זוכר את כל היסטוריית השיחה.
    כשאתה מוסיף עוד הודעות, שים לב לגדול ספירת אסימונים.

    **תובנה חיוני:** זיכרון לטווח קצר הוא הקשר המאוחסן בשיחה הנוכחית.
    כאשר השיחה מסתיימת, הזיכרון הולך לאיבוד.
    """)

    # Initialize session state
    if "stm_messages" not in st.session_state:
        st.session_state.stm_messages = []
    if "stm_token_history" not in st.session_state:
        st.session_state.stm_token_history = []

    # Sidebar showing memory contents
    with st.sidebar:
        st.markdown("### 💭 תכנים זיכרון")
        if st.session_state.stm_messages:
            total_tokens = estimate_tokens(st.session_state.stm_messages)
            st.metric("📊 סך הכל אסימונים בזיכרון", total_tokens)

            st.markdown("**הודעות שיחה:**")
            for i, msg in enumerate(st.session_state.stm_messages, 1):
                role = "👤" if msg["role"] == "user" else "🤖"
                content_preview = msg["content"][:50] + "..." if len(msg["content"]) > 50 else msg["content"]
                st.caption(f"{role} הודעה {i}: {content_preview}")
        else:
            st.info("עדיין אין הודעות. התחל שיחה!")

        if st.button("🗑️ נקה זיכרון"):
            st.session_state.stm_messages = []
            st.session_state.stm_token_history = []
            st.rerun()

    # Chat interface
    st.markdown("### 💬 שיחה")

    # Display chat history
    for i, msg in enumerate(st.session_state.stm_messages):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input for new message
    user_input = st.chat_input("הקלד הודעה...")

    if user_input:
        try:
            if not os.getenv("GOOGLE_API_KEY"):
                st.error("❌ שגיאה: משתנה סביבה GOOGLE_API_KEY לא מוגדר")
                st.stop()

            # Add user message to history
            st.session_state.stm_messages.append({
                "role": "user",
                "content": user_input
            })

            # Display user message
            with st.chat_message("user"):
                st.markdown(user_input)

            # Get agent response
            with st.chat_message("assistant"):
                with st.status("🤖 סוכן חושב..."):
                    system_prompt = """You are a helpful AI assistant.
You have full access to the conversation history provided by the user.
Remember everything that has been discussed so far and reference previous context naturally.
Be concise but helpful.
Respond in Hebrew."""

                    # Convert messages format for Gemini
                    messages = []
                    for msg in st.session_state.stm_messages:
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
                    assistant_response = response.text

                st.markdown(assistant_response)

            # Add assistant response to history
            st.session_state.stm_messages.append({
                "role": "assistant",
                "content": assistant_response
            })

            # Calculate and store token count
            tokens = estimate_tokens(st.session_state.stm_messages)
            st.session_state.stm_token_history.append(tokens)

            st.rerun()
        except Exception as e:
            st.error(f"❌ שגיאה: {str(e)}")
            st.write(f"סוג שגיאה: {type(e).__name__}")

    # Statistics
    if st.session_state.stm_messages:
        st.markdown("---")
        st.markdown("### 📊 סטטיסטיקות זיכרון")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("סך הכל הודעות", len(st.session_state.stm_messages))

        with col2:
            user_msgs = sum(1 for m in st.session_state.stm_messages if m["role"] == "user")
            st.metric("הודעות משתמש", user_msgs)

        with col3:
            total_tokens = estimate_tokens(st.session_state.stm_messages)
            st.metric("סך הכל אסימונים", total_tokens)

        # Token growth chart
        if len(st.session_state.stm_token_history) > 1:
            st.markdown("### 📈 גדול אסימונים לאורך זמן")
            import pandas as pd
            df = pd.DataFrame({
                "Message": range(1, len(st.session_state.stm_token_history) + 1),
                "Cumulative Tokens": st.session_state.stm_token_history
            })
            st.line_chart(df.set_index("Message"), use_container_width=True)

        # Memory details
        with st.expander("📋 הצג זיכרון מלא"):
            st.json(st.session_state.stm_messages)
