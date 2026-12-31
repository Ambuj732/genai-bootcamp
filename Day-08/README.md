# 🚀 Day 08 - GenAI Bootcamp (AI Coding Mentor, ChatSession & Persistent Memory)

Welcome to **Day 08** of the GenAI Bootcamp! Today builds on Day 07's Google GenAI SDK integration by introducing **stateful multi-turn chat sessions**, a **sliding-window message history (last 10 messages)**, **automatic conversation logging**, a **`MemoryManager` persistence layer**, and the **AI Coding Mentor** CLI app.

---

## 📁 Folder Structure

```text
Day-08/
│
├── app.py              # Mini Project – AI Coding Mentor CLI application
├── chatbot.py          # GeminiClient wrapper (Ask, Explain Code, Debug Code)
├── chat_session.py     # ChatSession & MemoryManager classes
├── config.py           # Environment & configuration loader
├── conversation.txt    # Auto-generated conversation log
├── assignment_8.py     # Assignments 1–6 & Bonus Challenge demonstration
├── requirements.txt    # Project dependencies
└── README.md           # Documentation & usage guide
```

---

## ⚙️ Setup & Installation

### 1. Install Dependencies
```bash
cd Day-08
pip install -r requirements.txt
```

### 2. Configure `.env`
Create a `.env` file inside `Day-08/`:
```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
MODEL_NAME=gemini-flash-latest
```
*(Optional overrides: `MAX_HISTORY_MESSAGES`, `TEMPERATURE`, `MAX_OUTPUT_TOKENS`.)*

---

## 🛠 Mini Project – AI Coding Mentor ([`app.py`](app.py))

```text
=====================
AI CODING MENTOR
=====================
1 Ask AI
2 Explain Code
3 Debug Code
4 Show History
5 Reset Chat
6 Save Conversation
7 Exit
```

### Menu Features
1. **Ask AI** – Ask any coding question with multi-turn session context.
2. **Explain Code** – Paste multiline code (type `END` on a new line) and get a step-by-step explanation.
3. **Debug Code** – Paste multiline code (type `END` on a new line). Prompts Gemini to:
   - Find bugs in this code.
   - Suggest fixes.
   - Explain why.
4. **Show History** – Prints the entire active session (up to the last 10 messages).
5. **Reset Chat** – Clears in-memory history and resets `conversation.txt`.
6. **Save Conversation** – Explicitly writes the session to `conversation.txt`.
7. **Exit** – Saves the session and exits cleanly.

---

## ⭐ Bonus Challenge – `MemoryManager` ([`chat_session.py`](chat_session.py))

A dedicated persistence layer separated from session state:

| Method | Purpose |
| :--- | :--- |
| `save(messages, prompts, responses)` | Writes a readable, round-trip parseable log to `conversation.txt`. |
| `load()` | Loads previously saved messages from `conversation.txt`. |
| `clear()` | Clears stored memory in `conversation.txt` (and removes JSON export if requested). |
| `export_json(messages, prompts, responses, path)` | Exports structured conversation data to JSON (`conversation.json`). |

---

## 📚 Assignments Checklist

- [x] **Assignment 1:** Create `ChatSession` class ([`chat_session.py`](chat_session.py))
- [x] **Assignment 2:** Store all prompts (`session.prompts` / `get_prompts()`)
- [x] **Assignment 3:** Store all AI responses (`session.responses` / `get_responses()`)
- [x] **Assignment 4:** Create and update `conversation.txt` automatically (`auto_save=True`)
- [x] **Assignment 5:** Implement Reset Chat (`session.reset()`)
- [x] **Assignment 6:** Keep only the last 10 messages in `session.messages` (`max_messages=10`)

---

## 💻 How to Run

```bash
# Run the interactive AI Coding Mentor CLI
python app.py

# Run the assignment & Bonus Challenge verification script
# (Uses live Gemini API if GEMINI_API_KEY is set, otherwise runs offline demo mode)
python assignment_8.py
```
