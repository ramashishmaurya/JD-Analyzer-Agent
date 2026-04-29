import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

# ── Page Config ──────────────────────────────
st.set_page_config(
    page_title="JD Analyzer",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 JD Analyzer Agent")
st.caption("Job Description add here ")

# ── LLM Setup ────────────────────────────────
@st.cache_resource
def load_llm():
    return ChatOllama(model="llama3")

llm = load_llm()

# ── Session State ─────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

# ── Layout ────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 Input")

    jd = st.text_area(
        "Job Description paste here ",
        height=200,
        placeholder="We need a Python developer with FastAPI, Docker..."
    )

    skills = st.text_area(
        "current skills",
        height=150,
        placeholder="Python, FastAPI, MLflow..."
    )

    analyze_btn = st.button(
        "🔍 Analyze ",
        type="primary",
        use_container_width=True
    )

with col2:
    st.subheader("📊 Analysis")

    if analyze_btn and jd and skills:

        prompt = ChatPromptTemplate.from_template("""
        Tu ek expert career coach hai.

        Job Description:
        {jd}

        Candidate Skills:
        {skills}

        Yeh batao (Hindi mein):

        ✅ **Matching Skills** — kaunsi skills match karti hain

        ❌ **Missing Skills** — kya seekhna chahiye

        📚 **Top 3 Priority** — pehle kya seekhe

        📝 **Resume Tip** — ek actionable tip

        🎯 **Hire Hone Ki Chance** — % mein batao
        """)

        chain = prompt | llm

        # ✅ FIX 1: st.write → st.write_stream
        # st.write_stream() streaming text dikhata hai
        # aur final response return karta hai
        with st.spinner("Analyzing..."):
            with st.chat_message("assistant"):
                response = st.write_stream(
                    chain.stream({"jd": jd, "skills": skills})
                )

        # ✅ FIX 2: response ab actual text hai
        # write_stream() final string return karta hai
        st.session_state.chat_history.append(
            HumanMessage(content=f"JD: {jd}\nSkills: {skills}")
        )
        st.session_state.chat_history.append(
            AIMessage(content=response)
        )
        st.session_state.analysis_done = True

    elif analyze_btn:
        st.warning("JD aur Skills dono bharo pehle!")

# ── Chat Section ──────────────────────────────
if st.session_state.analysis_done:
    st.divider()
    st.subheader("💬 Follow-up Questions")

    # Purane messages dikhao (pehle 2 skip — initial analysis)
    for msg in st.session_state.chat_history[2:]:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.write(msg.content)
        else:
            with st.chat_message("assistant"):
                st.write(msg.content)

    # New question
    user_q = st.chat_input(
        "Kuch aur pucho... (e.g. AWS seekhne mein kitna time?)"
    )

    if user_q:
        with st.chat_message("user"):
            st.write(user_q)

        st.session_state.chat_history.append(
            HumanMessage(content=user_q)
        )

        with st.chat_message("assistant"):
            # ✅ Yeh sahi tha — st.write_stream use ho raha hai
            response = st.write_stream(
                llm.stream(st.session_state.chat_history)
            )

        st.session_state.chat_history.append(
            AIMessage(content=response)
        )