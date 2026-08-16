# 🚀 Day 07 - GenAI Bootcamp (Google GenAI SDK, LLM API Integration & Prompt Engineering)

Welcome to **Day 07** of the GenAI Bootcamp! Today marks our first hands-on transition into **Real Generative AI & Large Language Models (LLMs)** using the official **Google GenAI Python SDK (`google-genai`)**, building custom SDK wrappers, exploring prompt engineering, and developing the **AI Study Assistant** CLI application.

---

## 📁 Repository Structure

```
Day-07/
│
├── app.py              # Mini Project – AI Study Assistant CLI application
├── chatbot.py          # GeminiClient SDK wrapper (Bonus Challenge)
├── config.py           # Configuration loader (API_KEY, MODEL_NAME from .env)
├── .env                # Secret environment variables (GEMINI_API_KEY, MODEL_NAME)
├── requirements.txt    # Project dependencies (google-genai, python-dotenv)
└── README.md           # Complete walkthrough, prompt guide, & documentation
```

---

## ⚙️ Setup & Installation (Parts 5–7)

### **1. Install SDK Dependencies**
```bash
pip install google-genai python-dotenv
```

### **2. Configure `.env` File**
Create a `.env` file in the `Day-07/` folder:
```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
MODEL_NAME=gemini-2.5-flash
```

### **3. Load Configuration (`config.py`)**
```python
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")
```

---

## 🧠 Core LLM Concepts & Walkthrough (Parts 8–13)

### **1. Making Your First LLM API Call (Part 8)**
```python
from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain REST API in simple words."
)

print(response.text)
```

### **2. Prompt Engineering Best Practices (Part 11)**
- ❌ **Weak Prompt:** *"Explain Python."*
- ✅ **Optimized Prompt:** *"Explain Python to a MERN stack developer in 5 points with comparative code examples."*

### **3. Model Hyperparameters (Part 12)**

| Parameter | Range | Effect & Purpose |
| :--- | :--- | :--- |
| **`temperature`** | `0.0` to `2.0` | Controls randomness. `0.0` = Deterministic/Factual (code, math); `1.0+` = Creative/Brainstorming. |
| **`max_output_tokens`** | Integer | Limits response length (e.g. `100` for concise summaries, `2000` for detailed guides). |
| **`top_p`** | `0.0` to `1.0` | Nucleus sampling: restricts token selection to the cumulative probability mass `p`. |

### **4. Error Handling (Part 13)**
Always wrap API calls to catch authentication errors, quota limits, and network dropouts:
```python
try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print(response.text)
except Exception as e:
    print(f"[API Error]: {e}")
```

---

## 🛠 Mini Project – AI Study Assistant ([`app.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-07/app.py))

```
================================
      AI STUDY ASSISTANT
================================
1 Ask AI
2 Python Interview
3 JavaScript Interview
4 Explain Code
5 Exit
================================
```

### **Menu Features:**
- **Option 1 (Ask AI):** Free-form query input to the Gemini model.
- **Option 2 (Python Interview):** Automatically prompts Gemini for a real-world Python interview question with full explanation and solution.
- **Option 3 (JavaScript Interview):** Automatically prompts Gemini for an ES6+ JavaScript interview question.
- **Option 4 (Explain Code):** Accepts multiline code pasted by the user and explains it step-by-step for beginners.
- **Option 5 (Exit):** Clean exit.

---

## ⭐ Bonus Challenge – `GeminiClient` SDK Wrapper ([`chatbot.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-07/chatbot.py))

A clean, production-grade wrapper class for Google GenAI:
```python
from chatbot import GeminiClient

client = GeminiClient()

# Free-form query
res = client.ask("What is RAG in AI?")

# Python Interview Question
py_q = client.python_question()

# JavaScript Interview Question
js_q = client.js_question()

# Code Explanation
code_exp = client.explain_code("""
def fib(n):
    return n if n <= 1 else fib(n-1) + fib(n-2)
""")
```

---

## 💻 How to Run Day 07

```bash
# 1. Navigate to Day-07 directory
cd Day-07

# 2. Run the AI Study Assistant
python app.py
```
