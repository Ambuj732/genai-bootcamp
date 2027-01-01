import sys
from typing import Optional

from config import (
    API_KEY,
    DEFAULT_TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    MODEL_NAME,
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
    Wrapper around the official Google GenAI SDK tailored for AI Prompt Lab.
    Supports standard text generation, optional system role instruction,
    and structured JSON mode.
    """

    def __init__(
        self,
        api_key: Optional[str] = API_KEY,
        model_name: str = MODEL_NAME,
    ):
        self.api_key = api_key.strip() if isinstance(api_key, str) else api_key
        self.model_name = (model_name or "gemini-flash-latest").strip()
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

    def ask(
        self,
        prompt: str,
        temperature: float = DEFAULT_TEMPERATURE,
        max_tokens: int = MAX_OUTPUT_TOKENS,
        system_instruction: Optional[str] = None,
        json_mode: bool = False,
    ) -> str:
        """Sends a prompt to Gemini with error handling and optional JSON mode."""
        if not self._client:
            return (
                "[Error] Gemini Client is not initialized. "
                "Please verify your GEMINI_API_KEY in Day-09/.env."
            )

        if not prompt or not prompt.strip():
            return "[Warning] Prompt cannot be empty."

        try:
            from google.genai import types

            config_kwargs = {
                "temperature": temperature,
                "max_output_tokens": max_tokens,
                "automatic_function_calling": types.AutomaticFunctionCallingConfig(disable=True),
            }
            if system_instruction:
                config_kwargs["system_instruction"] = system_instruction
            if json_mode:
                config_kwargs["response_mime_type"] = "application/json"

            config = types.GenerateContentConfig(**config_kwargs)
            response = self._client.models.generate_content(
                model=self.model_name,
                contents=prompt.strip(),
                config=config,
            )
            return response.text if response and response.text else "[!] Empty response received."
        except Exception as e:
            err_msg = str(e)
            if "ACCESS_TOKEN_TYPE_UNSUPPORTED" in err_msg or "API key not valid" in err_msg:
                return (
                    f"[Error generating content]: {err_msg}\n\n"
                    "[Hint] Your GEMINI_API_KEY was rejected by generativelanguage.googleapis.com (401 UNAUTHENTICATED).\n"
                    "  1. If you restricted an 'AQ.' key in Google Cloud Console, select "
                    "'Generative Language API' (not 'Gemini API') under API restrictions.\n"
                    "  2. Copy the full unmasked key from https://aistudio.google.com/apikey "
                    "(or create a fresh key) and update Day-09/.env.\n"
                    "  3. Ensure you are not using a Vertex AI-only or expired/revoked key."
                )
            return f"[Error generating content]: {err_msg}"


if __name__ == "__main__":
    client = GeminiClient()
    if client.is_ready:
        print(client.ask("Define prompt engineering in one concise sentence."))
    else:
        print("GeminiClient initialized without API key. Add GEMINI_API_KEY to Day-09/.env to test live calls.")
