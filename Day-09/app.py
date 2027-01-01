import json
import sys

from chatbot import GeminiClient
from config import DEFAULT_ROLE
from prompt_templates import PromptManager

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def display_menu() -> None:
    """Displays the AI Prompt Lab console menu."""
    print("\n" + "=" * 26)
    print("AI PROMPT LAB")
    print("=" * 26)
    print("1 Zero Shot")
    print("2 One Shot")
    print("3 Few Shot")
    print("4 Role Prompt")
    print("5 JSON Output")
    print("6 Compare Responses")
    print("7 Exit")


def print_block(title: str, content: str) -> None:
    """Prints a cleanly formatted output section."""
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)
    print(content)
    print("=" * 50)


def format_json_if_valid(raw_text: str) -> str:
    """Pretty-prints JSON if valid; otherwise returns raw text unchanged."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
    try:
        parsed = json.loads(cleaned)
        return json.dumps(parsed, indent=2, ensure_ascii=False)
    except json.JSONDecodeError:
        return raw_text


def main() -> None:
    """Main interactive loop for AI Prompt Lab."""
    prompt_manager = PromptManager()
    client = GeminiClient()

    try:
        while True:
            display_menu()
            try:
                choice = input("Enter your choice (1-7): ").strip()
            except EOFError:
                print("\nExiting AI Prompt Lab.")
                break

            if choice == "1":
                print("\n--- 1. Zero Shot ---")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                prompt = prompt_manager.zero_shot(task)
                print("\n[AI Thinking...]")
                response = client.ask(prompt)
                print_block("Zero Shot Response", response)

            elif choice == "2":
                print("\n--- 2. One Shot ---")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                prompt = prompt_manager.one_shot(task)
                print("\n[AI Thinking...]")
                response = client.ask(prompt, temperature=0.5)
                print_block("One Shot Response", response)

            elif choice == "3":
                print("\n--- 3. Few Shot ---")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                prompt = prompt_manager.few_shot(task)
                print("\n[AI Thinking...]")
                response = client.ask(prompt, temperature=0.4)
                print_block("Few Shot Response", response)

            elif choice == "4":
                print("\n--- 4. Role Prompt ---")
                print(f"Role: {DEFAULT_ROLE}")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                prompt = prompt_manager.role_prompt(task, role=DEFAULT_ROLE)
                print("\n[AI Thinking...]")
                response = client.ask(prompt, system_instruction=DEFAULT_ROLE, temperature=0.5)
                print_block("Role Prompt Response (Senior Google Engineer)", response)

            elif choice == "5":
                print("\n--- 5. JSON Output ---")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                prompt = prompt_manager.json_prompt(task)
                print("\n[AI Thinking...]")
                response = client.ask(prompt, temperature=0.3, json_mode=True)
                print_block("JSON Output Response", format_json_if_valid(response))

            elif choice == "6":
                print("\n--- 6. Compare Responses (Zero Shot vs Few Shot) ---")
                task = input("Enter your prompt/question: ").strip()
                if not task:
                    print("[!] Prompt cannot be empty.")
                    continue
                zero_prompt = prompt_manager.zero_shot(task)
                few_prompt = prompt_manager.few_shot(task)
                print("\n[Generating Zero Shot & Few Shot responses...]")
                zero_resp = client.ask(zero_prompt, temperature=0.6)
                few_resp = client.ask(few_prompt, temperature=0.4)
                print_block("ZERO SHOT RESPONSE", zero_resp)
                print_block("FEW SHOT RESPONSE", few_resp)

            elif choice == "7":
                print("\nThank you for using AI Prompt Lab. Happy Prompting!")
                break

            else:
                print("[!] Invalid choice. Please enter a number between 1 and 7.")

    except KeyboardInterrupt:
        print("\n\nExiting AI Prompt Lab. Goodbye!")


if __name__ == "__main__":
    main()
