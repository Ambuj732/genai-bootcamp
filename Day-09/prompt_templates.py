from pathlib import Path
from typing import Optional

from config import DEFAULT_ROLE, PROMPTS_DIR

# ---------------------------------------------------------------------------
# Assignment 1 & 2: 5 Reusable Prompt Templates
# ---------------------------------------------------------------------------
ZERO_SHOT_TEMPLATE = "{task}"

ONE_SHOT_TEMPLATE = (
    "Follow the exact style and clarity of this example:\n\n"
    "Example Input: {example_input}\n"
    "Example Output: {example_output}\n\n"
    "Now answer:\n"
    "Input: {task}\n"
    "Output:"
)

FEW_SHOT_TEMPLATE = (
    "Follow the pattern, structure, and concise teaching style shown in these examples:\n\n"
    "{examples_block}\n"
    "Now answer:\n"
    "Input: {task}\n"
    "Output:"
)

ROLE_PROMPT_TEMPLATE = (
    "{role}\n\n"
    "Provide a clear, accurate, production-grade answer with practical best practices "
    "and trade-offs where relevant.\n\n"
    "Task: {task}"
)

JSON_OUTPUT_TEMPLATE = (
    "Respond ONLY with valid JSON. Do not include markdown fences or extra commentary.\n"
    "{schema_section}"
    "Task: {task}"
)

PROMPT_TEMPLATES = {
    "zero_shot": ZERO_SHOT_TEMPLATE,
    "one_shot": ONE_SHOT_TEMPLATE,
    "few_shot": FEW_SHOT_TEMPLATE,
    "role_prompt": ROLE_PROMPT_TEMPLATE,
    "json_output": JSON_OUTPUT_TEMPLATE,
}

# Default examples for One-Shot and Few-Shot prompting
DEFAULT_ONE_SHOT_EXAMPLE = (
    "Explain HTTP Status Code 404.",
    "What it is: The server cannot find the requested resource. "
    "Why it matters: Helps clients distinguish missing URLs from server crashes. "
    "Quick example: Visiting /users/9999 when user 9999 does not exist.",
)

DEFAULT_FEW_SHOT_EXAMPLES = [
    (
        "Explain DNS.",
        "Concept: DNS (Domain Name System)\n"
        "Simple Definition: The internet's phonebook that maps domain names to IP addresses.\n"
        "How It Works:\n"
        "  1. Browser asks a DNS resolver for the domain.\n"
        "  2. Resolver looks up the matching IP address.\n"
        "  3. Browser connects to that IP address.\n"
        "Analogy: Like looking up a friend's phone number by searching their name in Contacts.\n"
        "Key Benefit: Humans remember readable names instead of numeric IP addresses.",
    ),
    (
        "Explain HTTPS.",
        "Concept: HTTPS (Hypertext Transfer Protocol Secure)\n"
        "Simple Definition: Encrypted HTTP using TLS to protect data in transit.\n"
        "How It Works:\n"
        "  1. Client and server perform a TLS handshake.\n"
        "  2. Server proves identity with a digital certificate.\n"
        "  3. Both sides exchange encrypted messages.\n"
        "Analogy: Like sending a letter inside a locked armored box instead of a postcard.\n"
        "Key Benefit: Prevents eavesdropping and tampering between user and server.",
    ),
]


class PromptManager:
    """
    Bonus Challenge: Centralized prompt builder supporting all major prompting strategies.

    Methods:
        - zero_shot()
        - one_shot()
        - few_shot()
        - role_prompt()
        - json_prompt()
    """

    def __init__(self, prompts_dir: Path | str = PROMPTS_DIR):
        self.prompts_dir = Path(prompts_dir)
        self.templates = dict(PROMPT_TEMPLATES)

    def zero_shot(self, task: str) -> str:
        """Builds a direct prompt with no examples."""
        return self.templates["zero_shot"].format(task=task.strip())

    def one_shot(
        self,
        task: str,
        example_input: str = DEFAULT_ONE_SHOT_EXAMPLE[0],
        example_output: str = DEFAULT_ONE_SHOT_EXAMPLE[1],
    ) -> str:
        """Builds a prompt guided by a single input/output example."""
        return self.templates["one_shot"].format(
            example_input=example_input.strip(),
            example_output=example_output.strip(),
            task=task.strip(),
        )

    def few_shot(
        self,
        task: str,
        examples: Optional[list[tuple[str, str]]] = None,
    ) -> str:
        """Builds a prompt guided by multiple input/output examples."""
        chosen_examples = examples if examples else DEFAULT_FEW_SHOT_EXAMPLES
        blocks = []
        for idx, (ex_in, ex_out) in enumerate(chosen_examples, start=1):
            blocks.append(f"Example {idx}:\nInput: {ex_in.strip()}\nOutput:\n{ex_out.strip()}")
        examples_block = "\n\n".join(blocks)
        return self.templates["few_shot"].format(
            examples_block=examples_block,
            task=task.strip(),
        )

    def role_prompt(self, task: str, role: str = DEFAULT_ROLE) -> str:
        """Builds a role-conditioned prompt (defaults to Senior Google Engineer)."""
        return self.templates["role_prompt"].format(
            role=role.strip(),
            task=task.strip(),
        )

    def json_prompt(self, task: str, schema_hint: Optional[str] = None) -> str:
        """Builds a prompt instructing the model to return strictly valid JSON."""
        schema_section = f"Expected JSON structure:\n{schema_hint.strip()}\n\n" if schema_hint else ""
        return self.templates["json_output"].format(
            schema_section=schema_section,
            task=task.strip(),
        )

    def load_prompt_file(self, filename: str) -> str:
        """Loads a prompt template file from the prompts/ directory."""
        path = self.prompts_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Prompt file not found: {path}")
        return path.read_text(encoding="utf-8").strip()
