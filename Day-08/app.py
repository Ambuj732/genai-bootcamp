import sys

from chat_session import ChatSession, MemoryManager
from chatbot import GeminiClient
from config import CONVERSATION_FILE, MAX_HISTORY_MESSAGES

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def display_menu() -> None:
    """Displays the AI Coding Mentor console menu."""
    print("\n" + "=" * 21)
    print("AI CODING MENTOR")
    print("=" * 21)
    print("1 Ask AI")
    print("2 Explain Code")
    print("3 Debug Code")
    print("4 Show History")
    print("5 Reset Chat")
    print("6 Save Conversation")
    print("7 Exit")


def get_multiline_code() -> str:
    """Collects multiline code input until the user enters 'END' on a new line."""
    print("\nPaste your code below (type 'END' on a new line when finished):")
    lines: list[str] = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines).strip()


def print_response(title: str, response: str) -> None:
    """Prints a formatted AI response block."""
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)
    print(response)
    print("=" * 50)


def main() -> None:
    """Main interactive loop for the AI Coding Mentor CLI."""
    memory = MemoryManager(txt_path=CONVERSATION_FILE)
    session = ChatSession(
        max_messages=MAX_HISTORY_MESSAGES,
        auto_save=True,
        memory_manager=memory,
    )
    client = GeminiClient()

    try:
        while True:
            display_menu()
            try:
                choice = input("Enter your choice (1-7): ").strip()
            except EOFError:
                print("\nExiting AI Coding Mentor.")
                break

            if choice == "1":
                print("\n--- 1. Ask AI ---")
                prompt = input("Ask your coding question: ").strip()
                if not prompt:
                    print("[!] Question cannot be empty.")
                    continue
                print("\n[AI Thinking...]")
                answer = client.ask(prompt, history=session.get_history())
                print_response("AI Response", answer)
                session.add_exchange(prompt, answer)

            elif choice == "2":
                print("\n--- 2. Explain Code ---")
                code = get_multiline_code()
                if not code:
                    print("[!] No code provided.")
                    continue
                print("\n[Explaining code...]")
                explanation = client.explain_code(code, history=session.get_history())
                print_response("Code Explanation", explanation)
                session.add_exchange(f"[Explain Code]\n{code}", explanation)

            elif choice == "3":
                print("\n--- 3. Debug Code ---")
                code = get_multiline_code()
                if not code:
                    print("[!] No code provided.")
                    continue
                print("\n[Debugging code...]")
                debug_report = client.debug_code(code, history=session.get_history())
                print_response("Debug Analysis & Fixes", debug_report)
                session.add_exchange(f"[Debug Code]\n{code}", debug_report)

            elif choice == "4":
                print("\n--- 4. Show History ---")
                print(session.get_formatted_history())

            elif choice == "5":
                print("\n--- 5. Reset Chat ---")
                session.reset()
                print("[✓] Chat history has been cleared.")

            elif choice == "6":
                print("\n--- 6. Save Conversation ---")
                saved_path = session.save()
                print(f"[✓] Conversation saved to '{saved_path.name}' ({saved_path}).")

            elif choice == "7":
                saved_path = session.save()
                print(f"\n[✓] Session saved to '{saved_path.name}'.")
                print("Goodbye! Happy Coding!")
                break

            else:
                print("[!] Invalid choice. Please enter a number between 1 and 7.")

    except KeyboardInterrupt:
        session.save()
        print("\n\n[✓] Interrupted. Conversation saved. Goodbye!")


if __name__ == "__main__":
    main()
