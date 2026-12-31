import sys
from typing import Optional

from config import (
    API_KEY,
    DEFAULT_TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    MODEL_NAME,
    SYSTEM_INSTRUCTION,
    warn_if_missing_api_key,
)

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class GeminiClient:
    """
    Wrapper around the official Google GenAI SDK tailored for AI Coding Mentor.
    Supports multi-turn conversation history, code explanation, and debugging.
    """

    def __init__(
        self,
        api_key: Optional[str] = API_KEY,
        model_name: str = MODEL_NAME,
        system_instruction: str = SYSTEM_INSTRUCTION,
    ):
        self.api_key = api_key.strip() if isinstance(api_key, str) else api_key
        self.model_name = (model_name or "gemini-flash-latest").strip()
        self.system_instruction = system_instruction
        self._client = None
        self._initialize_client()

    def _initialize_client(self) -> None:
        """Initializes the official google-genai Client."""
        if not self.api_key or self.api_key == "YOUR_API_KEY":
            if self.api_key is API_KEY:
                warn_if_missing_api_key()
            self._client = None
            return

        try:
            from google import genai

            self._client = genai.Client(api_key=self.api_key)
        except ImportError:
            print("[Error] google-genai package not found. Run 'pip install -r requirements.txt'.")
            self._client = None
        except Exception as e:
            print(f"[Error] Failed to initialize Gemini Client: {e}")
            self._client = None

    @property
    def is_ready(self) -> bool:
        """Returns True if the underlying Gemini client is initialized."""
        return self._client is not None

    def _build_contents(self, prompt: str, history: Optional[list[dict]] = None):
        """Builds single-turn or multi-turn content payloads for google-genai."""
        clean_prompt = prompt.strip()
        if not history:
            return clean_prompt

        from google.genai import types

        contents = []
        for msg in history:
            role = msg.get("role", "user")
            gemini_role = "model" if role in ("assistant", "model") else "user"
            text = str(msg.get("content", "")).strip()
            if text:
                contents.append(
                    types.Content(
                        role=gemini_role,
                        parts=[types.Part.from_text(text=text)],
                    )
                )
        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=clean_prompt)],
            )
        )
        return contents

    def ask(
        self,
        prompt: str,
        history: Optional[list[dict]] = None,
        temperature: float = DEFAULT_TEMPERATURE,
        max_tokens: int = MAX_OUTPUT_TOKENS,
    ) -> str:
        """Sends a prompt (with optional prior history) to Gemini with error handling."""
        if not self._client:
            return "[Error] Gemini Client is not initialized. Please verify your GEMINI_API_KEY in Day-08/.env."

        if not prompt or not prompt.strip():
            return "[Warning] Prompt cannot be empty."

        try:
            from google.genai import types

            config = types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
                system_instruction=self.system_instruction,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
            )
            contents = self._build_contents(prompt, history=history)
            response = self._client.models.generate_content(
                model=self.model_name,
                contents=contents,
                config=config,
            )
            return response.text if response and response.text else "[!] Empty response received."
        except Exception as e:
            err_msg = str(e)
            if "ACCESS_TOKEN_TYPE_UNSUPPORTED" in err_msg or "API key not valid" in err_msg:
                return (
                    f"[Error generating content]: {err_msg}\n\n"
                    "[Hint] Your GEMINI_API_KEY was rejected by generativelanguage.googleapis.com (401 UNAUTHENTICATED).\n"
                    "  1. If you created an 'AQ.' key in Google Cloud / AI Studio and restricted it, "
                    "select 'Generative Language API' (not 'Gemini API') under API restrictions.\n"
                    "  2. Make sure the full, unmasked key was copied using the 'Copy' button in "
                    "https://aistudio.google.com/apikey (or generate a fresh API key).\n"
                    "  3. Ensure you are not using a Vertex AI-only or expired/revoked key, and "
                    "remove any stale GEMINI_API_KEY / GOOGLE_API_KEY / GOOGLE_APPLICATION_CREDENTIALS env vars."
                )
            return f"[Error generating content]: {err_msg}"

    def explain_code(self, code: str, history: Optional[list[dict]] = None) -> str:
        """Explains pasted code clearly step-by-step."""
        if not code or not code.strip():
            return "[Warning] No code provided to explain."

        prompt = (
            "Explain this code step-by-step. "
            "Describe what it does, how it works, and any best practices or improvements:\n\n"
            f"```\n{code.strip()}\n```"
        )
        return self.ask(prompt, history=history, temperature=0.4)

    def debug_code(self, code: str, history: Optional[list[dict]] = None) -> str:
        """Finds bugs in pasted code, suggests fixes, and explains why."""
        if not code or not code.strip():
            return "[Warning] No code provided to debug."

        prompt = (
            "Find bugs in this code.\n"
            "Suggest fixes.\n"
            "Explain why.\n\n"
            f"```\n{code.strip()}\n```"
        )
        return self.ask(prompt, history=history, temperature=0.3)


if __name__ == "__main__":
    client = GeminiClient()
    if client.is_ready:
        print("Testing GeminiClient with sample prompt...")
        print(client.ask("What is a Python list comprehension in one sentence?"))
    else:
        print("GeminiClient initialized without API key. Add GEMINI_API_KEY to Day-08/.env to test live calls.")
