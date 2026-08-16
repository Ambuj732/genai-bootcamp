import sys
from config import API_KEY, MODEL_NAME

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class GeminiClient:
    """
    ⭐ Bonus Challenge: Real SDK wrapper around the Google GenAI Client.
    Encapsulates client initialization, custom parameters, and specialized study prompts.
    """

    def __init__(self, api_key: str = API_KEY, model_name: str = MODEL_NAME):
        self.api_key = api_key
        self.model_name = model_name or "gemini-flash-latest"
        self._client = None
        self._initialize_client()

    def _initialize_client(self):
        """
        Initializes the official google-genai Client.
        """
        try:
            from google import genai
            self._client = genai.Client(api_key=self.api_key)
        except ImportError:
            print("[Error] google-genai package not found. Run 'pip install google-genai'.")
            self._client = None
        except Exception as e:
            print(f"[Error] Failed to initialize Gemini Client: {e}")
            self._client = None

    def ask(self, prompt: str, temperature: float = 0.7, max_tokens: int = 1500) -> str:
        """
        Sends a custom prompt to the Gemini model with error handling.
        """
        if not self._client:
            return "[Error] Gemini Client is not initialized. Please verify your API key."

        if not prompt or not prompt.strip():
            return "[Warning] Prompt cannot be empty."

        try:
            from google.genai import types
            config = types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_tokens
            )
            response = self._client.models.generate_content(
                model=self.model_name,
                contents=prompt.strip(),
                config=config
            )
            return response.text if response and response.text else "[!] Empty response received."
        except Exception as e:
            return f"[Error generating content]: {e}"

    def python_question(self) -> str:
        """
        Fetches a single Python interview question with a comprehensive answer.
        """
        prompt = (
            "Give me one insightful Python interview question with a detailed explanation, "
            "practical code example, and interview tips."
        )
        return self.ask(prompt, temperature=0.6)

    def js_question(self) -> str:
        """
        Fetches a single JavaScript interview question with a comprehensive answer.
        """
        prompt = (
            "Give me one insightful JavaScript interview question with a detailed explanation, "
            "practical code example (ES6+), and interview tips."
        )
        return self.ask(prompt, temperature=0.6)

    def explain_code(self, code: str) -> str:
        """
        Explains the provided code snippet simply for a beginner.
        """
        if not code or not code.strip():
            return "[Warning] No code provided to explain."

        prompt = (
            "Explain this code step-by-step like I am a beginner. "
            "Break down what each line does, why it works, and point out any best practices:\n\n"
            f"```\n{code.strip()}\n```"
        )
        return self.ask(prompt, temperature=0.4)

    def chat_loop(self):
        """
        Continuous interactive chat loop with Gemini.
        """
        print("\n" + "=" * 45)
        print("Gemini AI Chat Session (Type 'exit' to quit)")
        print("=" * 45)
        while True:
            prompt = input("\nYou : ").strip()
            if prompt.lower() in ("exit", "quit"):
                print("Ending chat session.")
                break
            if not prompt:
                continue

            print("\nAI  :")
            response = self.ask(prompt)
            print(response)


if __name__ == "__main__":
    # Test client directly
    client = GeminiClient()
    print("Testing GeminiClient with sample prompt...")
    res = client.ask("Explain REST API in one simple sentence.")
    print("Response:", res)
