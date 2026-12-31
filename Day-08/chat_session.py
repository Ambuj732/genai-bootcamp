import json
import re
from datetime import datetime
from pathlib import Path
from typing import Optional

from config import CONVERSATION_FILE, JSON_EXPORT_FILE, MAX_HISTORY_MESSAGES

_HEADER_PATTERN = re.compile(
    r"^\[Message \d+\] \[([^\]]+)\] (USER|ASSISTANT):\s*$"
)
_DIVIDER = "-" * 60
_BANNER = "=" * 60


class MemoryManager:
    """
    Bonus Challenge: Persistent memory manager for chat sessions.

    Handles saving/loading readable conversation logs in text format,
    clearing stored memory, and exporting structured JSON snapshots.
    """

    def __init__(
        self,
        txt_path: Path | str = CONVERSATION_FILE,
        json_path: Path | str = JSON_EXPORT_FILE,
    ):
        self.txt_path = Path(txt_path)
        self.json_path = Path(json_path)

    def save(
        self,
        messages: list[dict],
        prompts: Optional[list[str]] = None,
        responses: Optional[list[str]] = None,
        title: str = "AI CODING MENTOR - CONVERSATION LOG",
    ) -> Path:
        """
        Saves conversation messages to the text log file (conversation.txt).
        The format is both human-readable and reliably parseable by load().
        """
        self.txt_path.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        lines = [
            _BANNER,
            title,
            f"Updated: {timestamp} | Stored Messages: {len(messages)}",
        ]
        if prompts is not None or responses is not None:
            p_count = len(prompts) if prompts is not None else 0
            r_count = len(responses) if responses is not None else 0
            lines.append(f"Total Prompts: {p_count} | Total AI Responses: {r_count}")
        lines.extend([_BANNER, ""])

        if not messages:
            lines.append("No messages in this session.")
            lines.append("")
        else:
            for index, msg in enumerate(messages, start=1):
                role = str(msg.get("role", "user")).upper()
                msg_time = msg.get("timestamp", timestamp)
                content = str(msg.get("content", "")).rstrip("\n")
                lines.append(f"[Message {index}] [{msg_time}] {role}:")
                lines.append(content)
                lines.append("")
                lines.append(_DIVIDER)
                lines.append("")

        self.txt_path.write_text("\n".join(lines), encoding="utf-8")
        return self.txt_path

    def load(self) -> list[dict]:
        """
        Loads previously saved messages from the text log file (conversation.txt).
        Returns an empty list if the file does not exist or has no messages.
        """
        if not self.txt_path.exists():
            return []

        raw_lines = self.txt_path.read_text(encoding="utf-8").splitlines()
        messages: list[dict] = []
        current_role: Optional[str] = None
        current_time: Optional[str] = None
        buffer: list[str] = []

        def _flush():
            if current_role is None:
                return
            # Trim trailing blank lines and the single divider line written by save()
            while buffer and buffer[-1] == "":
                buffer.pop()
            if buffer and buffer[-1] == _DIVIDER:
                buffer.pop()
            while buffer and buffer[-1] == "":
                buffer.pop()
            messages.append(
                {
                    "role": current_role,
                    "content": "\n".join(buffer),
                    "timestamp": current_time or "",
                }
            )

        for line in raw_lines:
            match = _HEADER_PATTERN.match(line)
            if match:
                _flush()
                current_time = match.group(1)
                current_role = match.group(2).lower()
                buffer = []
            elif current_role is not None:
                buffer.append(line)

        _flush()
        return messages

    def clear(self, remove_json: bool = True) -> None:
        """
        Clears stored conversation memory on disk.
        Writes a clean empty log to conversation.txt and removes the JSON export if present.
        """
        self.save(messages=[], prompts=[], responses=[])
        if remove_json and self.json_path.exists():
            self.json_path.unlink()

    def export_json(
        self,
        messages: list[dict],
        prompts: Optional[list[str]] = None,
        responses: Optional[list[str]] = None,
        path: Optional[Path | str] = None,
    ) -> Path:
        """
        Exports the conversation session to a structured JSON file.
        """
        target_path = Path(path) if path is not None else self.json_path
        target_path.parent.mkdir(parents=True, exist_ok=True)

        payload = {
            "exported_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "message_count": len(messages),
            "messages": messages,
            "prompts": prompts if prompts is not None else [
                m["content"] for m in messages if m.get("role") == "user"
            ],
            "responses": responses if responses is not None else [
                m["content"] for m in messages if m.get("role") == "assistant"
            ],
        }
        target_path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return target_path


class ChatSession:
    """
    Assignments 1–6:
    - Manages an interactive chat session with a sliding window of the last N messages (default 10).
    - Tracks all user prompts and all AI responses submitted during the session.
    - Automatically persists conversation history to conversation.txt via MemoryManager.
    - Supports resetting the session cleanly.
    """

    def __init__(
        self,
        max_messages: int = MAX_HISTORY_MESSAGES,
        auto_save: bool = True,
        memory_manager: Optional[MemoryManager] = None,
    ):
        if max_messages < 1:
            raise ValueError("max_messages must be at least 1.")
        self.max_messages = max_messages
        self.auto_save = auto_save
        self.memory = memory_manager or MemoryManager()

        # Sliding window of the last `max_messages` messages (Assignment 6)
        self.messages: list[dict] = []
        # Full session lists (Assignments 2 & 3)
        self.prompts: list[str] = []
        self.responses: list[str] = []

    def _create_entry(self, role: str, content: str) -> dict:
        return {
            "role": role,
            "content": content.strip(),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

    def _trim_history(self) -> None:
        """Retains only the last `max_messages` messages in memory."""
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]

    def add_user_message(self, prompt: str) -> dict:
        """Records a user prompt, enforces the sliding window, and auto-saves if enabled."""
        entry = self._create_entry("user", prompt)
        self.prompts.append(entry["content"])
        self.messages.append(entry)
        self._trim_history()
        if self.auto_save:
            self.save()
        return entry

    def add_ai_message(self, response: str) -> dict:
        """Records an AI response, enforces the sliding window, and auto-saves if enabled."""
        entry = self._create_entry("assistant", response)
        self.responses.append(entry["content"])
        self.messages.append(entry)
        self._trim_history()
        if self.auto_save:
            self.save()
        return entry

    def add_exchange(self, prompt: str, response: str) -> None:
        """Records a full prompt/response turn and saves once when auto_save is enabled."""
        user_entry = self._create_entry("user", prompt)
        ai_entry = self._create_entry("assistant", response)
        self.prompts.append(user_entry["content"])
        self.responses.append(ai_entry["content"])
        self.messages.extend([user_entry, ai_entry])
        self._trim_history()
        if self.auto_save:
            self.save()

    def get_history(self) -> list[dict]:
        """Returns a shallow copy of the stored messages (up to last `max_messages`)."""
        return [msg.copy() for msg in self.messages]

    def get_prompts(self) -> list[str]:
        """Returns a copy of all prompts recorded in this session."""
        return list(self.prompts)

    def get_responses(self) -> list[str]:
        """Returns a copy of all AI responses recorded in this session."""
        return list(self.responses)

    def get_formatted_history(self) -> str:
        """Returns a human-readable view of the current session history."""
        if not self.messages:
            return "No conversation history yet."

        lines = [
            _BANNER,
            f"CHAT HISTORY (Showing last {len(self.messages)} of max {self.max_messages} messages)",
            f"Total Prompts: {len(self.prompts)} | Total AI Responses: {len(self.responses)}",
            _BANNER,
        ]
        for index, msg in enumerate(self.messages, start=1):
            label = "You" if msg["role"] == "user" else "AI"
            lines.append(f"\n[{index}] {label} ({msg.get('timestamp', '')}):")
            lines.append(msg["content"])
            lines.append(_DIVIDER)
        return "\n".join(lines)

    def save(self) -> Path:
        """Saves the current session to conversation.txt via MemoryManager."""
        return self.memory.save(
            messages=self.messages,
            prompts=self.prompts,
            responses=self.responses,
        )

    def load(self) -> list[dict]:
        """
        Loads saved messages from disk into the session, enforcing max_messages.
        Rebuilds prompt and response lists from the loaded messages.
        """
        loaded = self.memory.load()
        self.messages = loaded[-self.max_messages:]
        self.prompts = [m["content"] for m in self.messages if m.get("role") == "user"]
        self.responses = [m["content"] for m in self.messages if m.get("role") == "assistant"]
        return self.get_history()

    def export_json(self, path: Optional[Path | str] = None) -> Path:
        """Exports the session history as JSON via MemoryManager."""
        return self.memory.export_json(
            messages=self.messages,
            prompts=self.prompts,
            responses=self.responses,
            path=path,
        )

    def reset(self, clear_file: Optional[bool] = None) -> None:
        """
        Assignment 5: Clears all in-memory history.
        Also clears the saved log file when clear_file is True (or defaults to auto_save).
        """
        self.messages.clear()
        self.prompts.clear()
        self.responses.clear()
        should_clear = self.auto_save if clear_file is None else clear_file
        if should_clear:
            self.memory.clear(remove_json=False)
