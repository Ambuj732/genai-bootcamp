import sys
import tempfile
from pathlib import Path

from chat_session import ChatSession, MemoryManager
from chatbot import GeminiClient
from config import CONVERSATION_FILE, MAX_HISTORY_MESSAGES

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


SAMPLE_TURNS = [
    (
        "What is a Python list comprehension?",
        "A list comprehension is a concise syntax for building a list from an iterable, e.g. [x * 2 for x in range(5)].",
    ),
    (
        "What is the difference between a list and a tuple?",
        "Lists are mutable (can be modified in place), whereas tuples are immutable and generally slightly faster.",
    ),
    (
        "Explain Python decorators simply.",
        "A decorator is a function that wraps another function to extend its behavior without modifying its source code.",
    ),
    (
        "Find bugs in this code.\nSuggest fixes.\nExplain why.\n\ndef divide(a, b):\n    return a / b",
        "Bug: dividing by zero raises ZeroDivisionError when b == 0. Fix: check `if b == 0: raise ValueError(...)` or handle it before dividing.",
    ),
    (
        "What does *args and **kwargs mean?",
        "*args collects extra positional arguments as a tuple; **kwargs collects extra keyword arguments as a dictionary.",
    ),
    (
        "How does exception handling work in Python?",
        "Use try/except/else/finally blocks to catch errors gracefully, run code when no error occurs, and always clean up resources.",
    ),
    (
        "Give one tip for writing clean Python code.",
        "Keep functions small and single-purpose, use descriptive variable names, and add type hints for clarity.",
    ),
]


def get_ai_reply(client: GeminiClient, prompt: str, history: list[dict], fallback: str) -> str:
    """Uses the live Gemini API when configured, otherwise falls back to a deterministic sample reply."""
    if client.is_ready:
        return client.ask(prompt, history=history)
    return fallback


def main() -> None:
    print("=" * 60)
    print("Day 08 - Assignment Solutions & Bonus Challenge Demo")
    print("=" * 60)

    # Assignment 1: Create ChatSession class (with MemoryManager)
    print("\n--- Assignment 1: Create ChatSession ---")
    memory = MemoryManager(txt_path=CONVERSATION_FILE)
    session = ChatSession(
        max_messages=MAX_HISTORY_MESSAGES,
        auto_save=True,
        memory_manager=memory,
    )
    print(f"[✓] Created ChatSession(max_messages={session.max_messages}, auto_save={session.auto_save})")

    # Initialize GeminiClient (optional live mode if GEMINI_API_KEY is set)
    client = GeminiClient()
    if client.is_ready:
        print("[✓] Live Gemini API detected. Using live model responses.")
    else:
        print("[i] Running in offline demo mode with sample responses (set GEMINI_API_KEY for live calls).")

    # Assignments 2, 3, 4 & 6: Store all prompts, all AI responses, auto-save, keep last 10 messages
    print("\n--- Assignments 2, 3, 4 & 6: Recording 7 Turns (14 Messages) ---")
    for idx, (prompt, fallback_reply) in enumerate(SAMPLE_TURNS, start=1):
        reply = get_ai_reply(client, prompt, session.get_history(), fallback_reply)
        session.add_exchange(prompt, reply)
        print(f"  Turn {idx}: total_prompts={len(session.get_prompts())}, "
              f"total_responses={len(session.get_responses())}, "
              f"stored_messages={len(session.get_history())}")

    print("\n[✓] Assignment 2 (Store all prompts):", len(session.get_prompts()), "prompts stored.")
    print("[✓] Assignment 3 (Store all AI responses):", len(session.get_responses()), "responses stored.")
    print(
        f"[✓] Assignment 4 (Auto-save conversation.txt): exists={CONVERSATION_FILE.exists()}, "
        f"path={CONVERSATION_FILE.name}"
    )
    print(
        f"[✓] Assignment 6 (Keep only last 10 messages): "
        f"len(session.messages)={len(session.get_history())} (max={session.max_messages})"
    )
    assert len(session.get_history()) == 10, "Session must keep only the last 10 messages!"
    assert session.get_history()[0]["content"] == SAMPLE_TURNS[2][0], "Oldest retained message should be Turn 3 prompt!"

    print("\n--- Current Session History (Last 10 Messages) ---")
    print(session.get_formatted_history())

    # Bonus Challenge: MemoryManager save(), load(), export_json(), clear()
    # Demonstrated in a temp directory so Day-08/conversation.txt stays populated.
    print("\n--- Bonus Challenge: MemoryManager Methods ---")
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        demo_memory = MemoryManager(
            txt_path=tmp_path / "demo_conversation.txt",
            json_path=tmp_path / "demo_conversation.json",
        )
        saved_txt = demo_memory.save(
            messages=session.get_history(),
            prompts=session.get_prompts(),
            responses=session.get_responses(),
        )
        loaded_messages = demo_memory.load()
        exported_json = demo_memory.export_json(
            messages=session.get_history(),
            prompts=session.get_prompts(),
            responses=session.get_responses(),
        )
        json_existed_before_clear = exported_json.exists()
        demo_memory.clear()
        after_clear = demo_memory.load()

        print(f"[✓] save()        -> {saved_txt.name} ({saved_txt.exists()})")
        print(f"[✓] load()        -> loaded {len(loaded_messages)} messages")
        print(f"[✓] export_json() -> {exported_json.name} ({json_existed_before_clear})")
        print(f"[✓] clear()       -> messages after clear: {len(after_clear)}")
        assert json_existed_before_clear, "export_json() must create the JSON file!"
        assert len(loaded_messages) == 10, "load() must restore all saved messages!"
        assert len(after_clear) == 0, "clear() must empty stored messages!"

    # Assignment 5: Implement Reset Chat (demonstrated on an isolated session)
    print("\n--- Assignment 5: Reset Chat ---")
    reset_session = ChatSession(max_messages=MAX_HISTORY_MESSAGES, auto_save=False)
    reset_session.add_exchange("Test prompt", "Test response")
    print("  Before reset -> messages:", len(reset_session.get_history()),
          "prompts:", len(reset_session.get_prompts()),
          "responses:", len(reset_session.get_responses()))
    reset_session.reset()
    print("  After reset  -> messages:", len(reset_session.get_history()),
          "prompts:", len(reset_session.get_prompts()),
          "responses:", len(reset_session.get_responses()))
    assert len(reset_session.get_history()) == 0
    assert len(reset_session.get_prompts()) == 0
    assert len(reset_session.get_responses()) == 0

    print("\n" + "=" * 60)
    print(f"All Day-08 checks passed! Log saved at: {CONVERSATION_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
