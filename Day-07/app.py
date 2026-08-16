import sys
from datetime import datetime
from pathlib import Path
from chatbot import GeminiClient

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# Path for conversation log file
CONVERSATION_FILE = Path(__file__).resolve().parent / "conversation.txt"


def append_to_conversation(prompt: str, response: str):
    """
    Appends a prompt and AI response to conversation.txt with timestamp.
    """
    try:
        with open(CONVERSATION_FILE, "a", encoding="utf-8") as file:
            file.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]\n")
            file.write(f"User Prompt : {prompt}\n\n")
            file.write(f"AI Response :\n{response}\n")
            file.write("-" * 60 + "\n\n")
    except Exception as e:
        print(f"[!] Failed to save conversation: {e}")


def display_menu():
    """
    Displays the AI Study Assistant console menu.
    """
    print("\n" + "=" * 32)
    print("      AI STUDY ASSISTANT")
    print("=" * 32)
    print("1 Ask AI")
    print("2 Python Interview")
    print("3 JavaScript Interview")
    print("4 Explain Code")
    print("5 Exit")
    print("=" * 32)


def get_multiline_code() -> str:
    """
    Collects multiline code input from the user until 'END' or double empty line.
    """
    print("\nPaste or write your code below (type 'END' on a new line when finished):")
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines)


def main():
    """
    Main application loop driving the AI Study Assistant.
    """
    client = GeminiClient()

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            print("\n--- 1. Ask AI ---")
            prompt = input("Ask your question: ").strip()
            if prompt:
                print("\n[AI Thinking...]")
                answer = client.ask(prompt)
                print("\n" + "-" * 40)
                print(answer)
                print("-" * 40)
                append_to_conversation(prompt, answer)
            else:
                print("[!] Question cannot be empty.")

        elif choice == "2":
            print("\n--- 2. Python Interview Question & Answer ---")
            print("[Generating Python interview question...]")
            answer = client.python_question()
            print("\n" + "=" * 50)
            print(answer)
            print("=" * 50)
            append_to_conversation("[Python Interview Question]", answer)

        elif choice == "3":
            print("\n--- 3. JavaScript Interview Question & Answer ---")
            print("[Generating JavaScript interview question...]")
            answer = client.js_question()
            print("\n" + "=" * 50)
            print(answer)
            print("=" * 50)
            append_to_conversation("[JavaScript Interview Question]", answer)

        elif choice == "4":
            print("\n--- 4. Explain Code ---")
            code = get_multiline_code()
            if code.strip():
                print("\n[Analyzing code structure...]")
                explanation = client.explain_code(code)
                print("\n" + "=" * 50)
                print(explanation)
                print("=" * 50)
                append_to_conversation(f"[Explain Code]\n{code}", explanation)
            else:
                print("[!] No code provided.")

        elif choice == "5":
            print("\nThank you for using AI Study Assistant. Happy Learning!")
            break

        else:
            print("[!] Invalid choice. Please choose a number between 1 and 5.")


if __name__ == "__main__":
    main()
