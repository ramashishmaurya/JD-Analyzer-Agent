# 🤖 JD Analyzer Agent

An AI-powered Job Description Analyzer built with **LangChain + Ollama + Streamlit**. Paste any Job Description, enter your current skills, and the AI will analyze the gap, suggest what to learn, and give resume tips — all in Hindi!

---

## 🎯 What It Does

```
User pastes JD + Skills
        ↓
AI analyzes the gap
        ↓
✅ Matching Skills    — what you already have
❌ Missing Skills     — what you need to learn
📚 Top 3 Priorities  — what to learn first
📝 Resume Tip        — one actionable tip
🎯 Hire Chance       — probability in %
        ↓
Follow-up chat — ask anything about the analysis!
```

----

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Streamlit** | Frontend UI |
| **LangChain** | LLM orchestration |
| **Ollama** | Local LLM (llama3) |
| **ChatPromptTemplate** | Structured prompts |
| **Session State** | Memory across reruns |

---

## 🚀 Quick Start

### Step 1 — Clone the repo

```bash
git clone https://github.com/ramashishmaurya/JD-Analyzer-Agent.git
cd JD-Analyzer-Agent
```

### Step 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Install Ollama + Pull model

```bash
# Install Ollama from ollama.com
# Then pull the model:
ollama pull llama3

# Make sure Ollama is running:
ollama serve
```

### Step 4 — Run the app

```bash
streamlit run app.py
```

Open browser: `http://localhost:8501` 🎉

---

## 💡 How to Use

```
1. Paste the Job Description in the left box
2. Enter your current skills below it
3. Click "🔍 Analyze Karo"
4. See the analysis on the right
5. Ask follow-up questions in the chat below!
```

---

## 🧠 LangChain Concepts Used

```python
# 1. ChatPromptTemplate — structured prompt banana
prompt = ChatPromptTemplate.from_template("...")

# 2. Chain — pipe operator se connect karo
chain = prompt | llm

# 3. Streaming — real time text dikhao
for chunk in chain.stream({"jd": jd, "skills": skills}):
    full_response += chunk.content

# 4. Memory — session state se history rakhna
st.session_state.chat_history.append(
    HumanMessage(content=user_input)
)
```
---



## 👤 Author

**Ramashish Maurya**
GitHub: [@ramashishmaurya](https://github.com/ramashishmaurya)
