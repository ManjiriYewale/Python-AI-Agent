import streamlit as st
from agents.agent import agent
from datetime import datetime

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Python AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
# 🤖 Python AI Agent

#### Your Intelligent AI Assistant

Powered by **LangGraph • LangChain • OpenRouter**
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) == 0:

    st.markdown("""
<div class="custom-card">

<h1>👋 Welcome to Python AI Agent</h1>

<p>
Your intelligent AI assistant powered by
<b>LangGraph</b>,
<b>LangChain</b> and
<b>OpenRouter</b>.
</p>

<hr>

<h2>✨ Features </h2>

✅ Mathematical Calculations<br>
✅ Currency Conversion<br>
✅ Live Weather Information

</div>
""", unsafe_allow_html=True)

st.write("### 💡 Try these examples")

col1, col2 = st.columns(2)

with col1:
    st.code("Weather in Mumbai")

    st.code("Convert 100 USD to INR")

with col2:
    st.code("Calculate 452 × 89")

    st.code("What can you do?")
    

with st.sidebar:
    st.title("🤖 Python AI Agent")
    st.caption("AI Assistant")

    st.divider()

    st.subheader("🛠 Available Tools")

    st.info("""
    ### 🧮 Calculator

    Perform instant calculations.
    """)

    st.info("""
    ### 💱 Currency Converter

    Convert currencies in real time.
    """)

    st.info("""
    ### 🌦 Weather

    Get live weather information.
    """)

    st.divider()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("🚀 Python AI Agent v1.0")

    st.caption("Made with ❤️ by Manjiri")
    

st.write("### 🚀 Quick Actions")

col1, col2, col3 = st.columns(3)

quick_prompt = None

with col1:
    if st.button("🌦 Weather"):
        quick_prompt = "Weather in Pune"

with col2:
    if st.button("💱 Convert"):
        quick_prompt = "Convert 100 USD to INR"

with col3:
    if st.button("🧮 Calculate"):
        quick_prompt = "Calculate 2345 * 567"

prompt = st.chat_input("💬 Ask me about weather, currency or calculations...")

if quick_prompt:
    prompt = quick_prompt

if prompt:

    st.caption(
    "Built with ❤️ using LangGraph • LangChain • OpenRouter • Streamlit"
    )


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        st.caption(message.get("time", ""))

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
            "time": datetime.now().strftime("%I:%M %p")
        }
    )

    with st.chat_message("user"):
        st.markdown(
            f"""
    <div class="user-message">

    <b>👤 You</b><br><br>

    {prompt}

    </div>
    """,
            unsafe_allow_html=True,
        )

    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            response = agent.invoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                },
                config={
                    "configurable": {
                        "thread_id": "chat_1"
                    }
                }
            )

            answer = response["messages"][-1].content
            tool_used = ""

            for msg in response["messages"]:
                if getattr(msg, "tool_calls", None):
                    for tool in msg.tool_calls:
                        name = tool["name"]

                        if name == "calculator_tool":
                            tool_used = "🧮 Calculator Tool"

                        elif name == "currency_tool":
                            tool_used = "💱 Currency Converter"

                        elif name == "weather_tool":
                            tool_used = "🌦 Weather Assistant"

            if tool_used:
                st.info(f"⚡ Tool Used: {tool_used}")

            st.markdown(
               f"""
            <div class="bot-message">

            <b>🤖 AI Assistant</b>

            <hr>

            {answer}

            </div>
            """,
                unsafe_allow_html=True,
            )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "time": datetime.now().strftime("%I:%M %p")
        }
    )

    st.divider()

    st.caption(
        "🚀 Python AI Agent • Built with LangGraph • LangChain • OpenRouter • Streamlit"
    )