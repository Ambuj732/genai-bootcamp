import os
import sys
from pathlib import Path
from chatbot import GeminiClient

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent
LANGCHAIN_FILE = BASE_DIR / "langchain_notes.txt"
CONVERSATION_FILE = BASE_DIR / "conversation.txt"

# Instantiate GeminiClient
client = GeminiClient()

# In-memory Chat History List (Assignment 4)
chat_history = []


# ------------------------------------------------------------
# 1. Ask Gemini: What is LangChain? -> Save in langchain_notes.txt
# ------------------------------------------------------------
def ask_and_save_langchain_notes() -> str:
    """
    Asks Gemini 'What is LangChain?' and saves the response in langchain_notes.txt.
    """
    prompt = "What is LangChain? Explain its core concepts, architecture, and use cases in AI development."
    print("\n--- 1. Asking Gemini: What is LangChain? ---")
    print(f"Prompt: '{prompt}'\n[AI Thinking...]\n")

    response = client.ask(prompt, temperature=0.5)

    # Save response to langchain_notes.txt
    with open(LANGCHAIN_FILE, "w", encoding="utf-8") as file:
        file.write(f"Topic: What is LangChain?\n")
        file.write("=" * 50 + "\n\n")
        file.write(response)

    print(response)
    print(f"\n[✓] Saved response to '{LANGCHAIN_FILE.name}' successfully.")

    # Record in chat_history
    chat_history.append({"prompt": prompt, "response": response})
    return response


# ------------------------------------------------------------
# 2. Ask: Explain RAG in simple language
# ------------------------------------------------------------
def ask_explain_rag() -> str:
    """
    Asks Gemini to explain RAG in simple beginner-friendly language.
    """
    prompt = "Explain RAG (Retrieval-Augmented Generation) in simple language with an intuitive real-world analogy."
    print("\n--- 2. Asking Gemini: Explain RAG in simple language ---")
    print(f"Prompt: '{prompt}'\n[AI Thinking...]\n")

    response = client.ask(prompt, temperature=0.6)
    print(response)

    # Record in chat_history
    chat_history.append({"prompt": prompt, "response": response})
    return response


# ------------------------------------------------------------
# 3. Ask: Difference between REST API and GraphQL
# ------------------------------------------------------------
def ask_rest_vs_graphql() -> str:
    """
    Asks Gemini for a structured comparison between REST API and GraphQL.
    """
    prompt = "What is the difference between REST API and GraphQL? Provide a clear breakdown covering architecture, data fetching, and pros/cons."
    print("\n--- 3. Asking Gemini: Difference between REST API and GraphQL ---")
    print(f"Prompt: '{prompt}'\n[AI Thinking...]\n")

    response = client.ask(prompt, temperature=0.5)
    print(response)

    # Record in chat_history
    chat_history.append({"prompt": prompt, "response": response})
    return response


# ------------------------------------------------------------
# 4 & 5. Chat History & Save to conversation.txt
# ------------------------------------------------------------
def save_full_conversation():
    """
    Writes the complete chat_history list into conversation.txt.
    """
    print("\n--- 4 & 5. Chat History & Saving to conversation.txt ---")
    print(f"Total conversation turns recorded in chat_history: {len(chat_history)}")

    with open(CONVERSATION_FILE, "w", encoding="utf-8") as file:
        file.write("=" * 60 + "\n")
        file.write("         AI STUDY ASSISTANT - CONVERSATION LOG\n")
        file.write("=" * 60 + "\n\n")

        for index, turn in enumerate(chat_history, start=1):
            file.write(f"--- Turn #{index} ---\n")
            file.write(f"User Prompt : {turn['prompt']}\n\n")
            file.write(f"AI Response :\n{turn['response']}\n")
            file.write("\n" + "-" * 60 + "\n\n")

    print(f"[✓] Full conversation history saved to '{CONVERSATION_FILE.name}' successfully.")


# ============================================================
# Main Execution
# ============================================================
def main():
    print("=" * 60)
    print("Day 07 - Assignment Solutions Demonstration")
    print("=" * 60)

    # 1. LangChain Notes
    ask_and_save_langchain_notes()

    # 2. Explain RAG
    ask_explain_rag()

    # 3. REST vs GraphQL
    ask_rest_vs_graphql()

    # 4 & 5. Save Conversation History
    save_full_conversation()
    print("=" * 60)


if __name__ == "__main__":
    main()
