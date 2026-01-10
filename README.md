# 🚀 AI App Builder (Agent-Based UI Generator)

An AI-powered web application builder that converts **natural language prompts into working web UIs** using a **multi-agent architecture**.  
The system plans, structures, generates, and **renders the app live** using Streamlit and LangGraph.

---

## 🌐 Live Demo

### ▶️ Try it Live

**Live App:**  
👉 **https://app-builder-cnbn9wuzqtlamzzy63xe4a.streamlit.app/**

> Enter a prompt like:
> - `Build a simple calculator web app`
> - `Create a todo app with add and delete functionality`
> - `Design a login page UI`

The app will:
1. Generate the project using AI agents  
2. Create actual HTML/CSS/JS files  
3. Render a **fully working UI preview instantly**

✅ No mockups  
✅ No screenshots  
✅ Real, interactive UI

---

## 🎥 Demo Flow

User Prompt
↓
Planner Agent → interprets intent
↓
Architect Agent → defines files & tasks
↓
Coder Agent → generates real code
↓
Files written to disk
↓
Streamlit renders live UI preview

yaml
Copy code

---

## ✨ Features

- 🧠 **Multi-Agent System** (Planner → Architect → Coder)
- 🗣️ **Natural Language Input**
- 📁 **Automatic File Generation**
- 🖥️ **Live UI Preview (HTML/CSS/JS)**
- 🔄 **Works for Multiple App Types**
- 🛑 **Deterministic & Demo-Safe Execution**
- ⚙️ **LangGraph Orchestration**

---

## 🏗️ Architecture Overview

### 🧩 Planner Agent
- Understands user intent  
- Converts prompt into a structured project plan  

### 🧩 Architect Agent
- Decides file structure and responsibilities  
- Creates step-by-step implementation tasks  

### 🧩 Coder Agent
- Generates **actual working code**
- Uses the original user prompt to avoid generic UI
- Writes files directly to disk  

### 🧩 LangGraph
- Controls execution as a **state machine**
- Ensures safe termination (no infinite loops)

---

## 🖥️ Live UI Preview (How It Works)

- Generated files (e.g. `index.html`) are saved in the project root  
- Streamlit reads the generated file  
- UI is rendered using an embedded iframe  
- Users interact with the app **immediately**

---

## 📁 Project Structure

```bash
app-builder/
├── app.py                 # Streamlit UI + live preview
├── agent/
│   ├── graph.py           # LangGraph + agents
│   ├── prompts.py         # Planner & architect prompts
│   ├── states.py          # State models
│   └── tools.py           # File read/write tools
├── index.html             # Generated UI (example output)
├── requirements.txt
└── README.md
🧠 Key Engineering Decisions
✔ Intent Preservation
The original user prompt flows through all agents, ensuring the generated UI directly matches the request.

✔ Deterministic Execution
No ReAct loops

Explicit step index (step_idx)

Graph stops reliably after file generation

✔ Demo-First Design
UI rendering is decoupled from agent success

Even partial generation is previewable

🛠️ Tech Stack
Python

Streamlit

LangGraph

LangChain

Groq API (LLaMA 3.1)

HTML / CSS / JavaScript

🚀 Run Locally
1️⃣ Clone the Repo
bash
Copy code
git clone https://github.com/zaid-khan55/app-builder.git
cd ai-app-builder
2️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Set API Key
bash
Copy code
export GROQ_API_KEY=your_api_key_here
(or use Streamlit secrets)

4️⃣ Start the App
bash
Copy code
streamlit run app.py
🧪 Example Prompts
Build a calculator web app

Create a todo app

Design a login page

Build a portfolio website

Create a chat UI layout

⚠️ Limitations
Frontend-focused (no backend APIs yet)

Generated code may require polishing for production

Designed for demos, prototyping, and interviews

🔮 Future Improvements
📦 Download project as ZIP

⚛️ React / Vue support

🧪 Code validation & linting

🔐 Sandbox execution

🌐 Backend generation (FastAPI)

🎯 What This Project Demonstrates
Agent-based system design

LangGraph state orchestration

Prompt engineering

Reliable AI-driven UI generation

Building demo-safe AI systems

🧑‍💻 Author
Zaid Khan
Aspiring Software Engineer | AI & ML Enthusiast

