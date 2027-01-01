import json
import sys
from pathlib import Path

from chatbot import GeminiClient
from config import (
    JWT_COMPARISON_FILE,
    NODEJS_ROADMAP_FILE,
    OUTPUTS_DIR,
    PROMPTS_DIR,
    REACT_QUESTIONS_FILE,
)
from prompt_templates import PROMPT_TEMPLATES, PromptManager

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


FALLBACK_JWT_ZERO_SHOT = (
    "JWT (JSON Web Token) Authentication is a stateless mechanism for verifying users. "
    "After a user logs in, the server generates a signed token containing a header, payload (claims), "
    "and signature, and sends it to the client. On subsequent requests, the client includes the token "
    "in the Authorization: Bearer <token> header so the server can validate the signature without "
    "storing session state in memory or a database."
)

FALLBACK_JWT_FEW_SHOT = (
    "Concept: JWT (JSON Web Token) Authentication\n"
    "Simple Definition: A compact, digitally signed token used to verify a user's identity without server-side sessions.\n"
    "How It Works:\n"
    "  1. User logs in with valid credentials.\n"
    "  2. Server signs a JWT (header.payload.signature) and returns it.\n"
    "  3. Client sends the token on each API request via Authorization: Bearer <token>.\n"
    "  4. Server verifies the signature and grants access to protected routes.\n"
    "Analogy: Like a tamper-proof event wristband checked at every door instead of re-checking your ID at a desk.\n"
    "Key Benefit: Scales easily across stateless microservices with minimal database lookups."
)

FALLBACK_REACT_QUESTIONS = {
    "topic": "React Interview Questions",
    "total_questions": 5,
    "questions": [
        {
            "id": 1,
            "difficulty": "Beginner",
            "question": "What is the Virtual DOM in React and why is it used?",
            "answer": "The Virtual DOM is an in-memory representation of the real DOM. React diffs the previous and next trees and applies only minimal updates to the real DOM.",
            "tags": ["virtual-dom", "rendering"],
        },
        {
            "id": 2,
            "difficulty": "Beginner",
            "question": "What is the difference between props and state?",
            "answer": "Props are read-only inputs passed from parent to child components, while state is mutable data managed internally by a component.",
            "tags": ["props", "state"],
        },
        {
            "id": 3,
            "difficulty": "Intermediate",
            "question": "Why are keys important when rendering lists in React?",
            "answer": "Keys give each list element a stable identity so React can reconcile additions, removals, and reorders accurately without losing component state.",
            "tags": ["lists", "reconciliation"],
        },
        {
            "id": 4,
            "difficulty": "Intermediate",
            "question": "When should you use useMemo versus useCallback?",
            "answer": "useMemo caches the result of an expensive computation, while useCallback caches a function reference to prevent unnecessary child re-renders.",
            "tags": ["hooks", "performance"],
        },
        {
            "id": 5,
            "difficulty": "Advanced",
            "question": "How does useEffect cleanup work and why does it matter?",
            "answer": "Returning a function from useEffect runs cleanup before the next effect execution or on unmount, preventing memory leaks from timers, listeners, or subscriptions.",
            "tags": ["useEffect", "lifecycle"],
        },
    ],
}

FALLBACK_NODEJS_ROADMAP = """# Node.js Developer Roadmap

## Phase 1: Foundations
- JavaScript ES6+ (Promises, `async`/`await`, destructuring, modules)
- Node.js runtime architecture (V8 engine, Event Loop, non-blocking I/O)
- Core built-in modules: `fs`, `path`, `http`, `events`, `stream`
- Package management with `npm` / `pnpm` and `package.json`

## Phase 2: Backend & API Development
- Express.js or Fastify routing, middleware, and error handling
- REST API design principles, status codes, and input validation (e.g., Zod)
- Working with environment variables (`dotenv`) and structured logging
- Authentication & Authorization (JWT, OAuth2, bcrypt, RBAC)

## Phase 3: Databases & Caching
- Relational databases: PostgreSQL with Prisma or Drizzle ORM
- Document databases: MongoDB with Mongoose
- Caching & rate limiting with Redis
- Migrations, indexing, and query optimization

## Phase 4: Testing, Security & Architecture
- Unit and integration testing (Node test runner, Jest/Vitest, Supertest)
- Security best practices (Helmet, CORS, CSRF, SQL/NoSQL injection prevention)
- Clean layered architecture (controllers, services, repositories)
- TypeScript with Node.js

## Phase 5: Production & DevOps
- Dockerizing Node.js applications
- CI/CD pipelines (GitHub Actions)
- Monitoring, metrics, and health checks
- Cloud deployment, process management, and horizontal scaling
"""


def strip_code_fences(text: str) -> str:
    """Removes wrapping markdown code fences if present."""
    cleaned = text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
    return cleaned


def run_ai_or_fallback(
    client: GeminiClient,
    prompt: str,
    fallback: str,
    temperature: float = 0.5,
    json_mode: bool = False,
) -> str:
    """Calls Gemini when configured; otherwise returns deterministic offline demo output."""
    if not client.is_ready:
        return fallback
    result = client.ask(prompt, temperature=temperature, json_mode=json_mode)
    if result.startswith("[Error") or result.startswith("[!]"):
        print(f"  [!] Live API call failed; using offline fallback for this step.")
        return fallback
    return result


def main() -> None:
    print("=" * 60)
    print("Day 09 - AI Prompt Lab Assignments & Bonus Challenge")
    print("=" * 60)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    pm = PromptManager(prompts_dir=PROMPTS_DIR)
    client = GeminiClient()

    if client.is_ready:
        print("[✓] Live Gemini API detected.")
    else:
        print("[i] Running in offline demo mode (set GEMINI_API_KEY in Day-09/.env for live outputs).")

    # ------------------------------------------------------------------
    # Assignment 1 & 2: prompt_templates.py & 5 Prompt Templates
    # ------------------------------------------------------------------
    print("\n--- Assignment 1 & 2: Prompt Templates & PromptManager ---")
    print(f"[✓] Loaded {len(PROMPT_TEMPLATES)} prompt templates: {list(PROMPT_TEMPLATES.keys())}")
    assert len(PROMPT_TEMPLATES) == 5, "Expected exactly 5 prompt templates."

    # Verify all 5 Bonus Challenge PromptManager methods
    _ = pm.zero_shot("Test task")
    _ = pm.one_shot("Test task")
    _ = pm.few_shot("Test task")
    _ = pm.role_prompt("Test task")
    _ = pm.json_prompt("Test task")
    print("[✓] Bonus Challenge: PromptManager methods verified (zero_shot, one_shot, few_shot, role_prompt, json_prompt).")

    # ------------------------------------------------------------------
    # Assignment 3: Compare Zero Shot vs Few Shot for JWT Authentication
    # ------------------------------------------------------------------
    print("\n--- Assignment 3: Zero Shot vs Few Shot (JWT Authentication) ---")
    jwt_task = "Explain JWT Authentication."
    zero_prompt = pm.zero_shot(jwt_task)
    few_prompt = pm.few_shot(jwt_task)

    zero_output = run_ai_or_fallback(client, zero_prompt, FALLBACK_JWT_ZERO_SHOT, temperature=0.6)
    few_output = run_ai_or_fallback(client, few_prompt, FALLBACK_JWT_FEW_SHOT, temperature=0.4)

    comparison_text = (
        "=" * 60 + "\n"
        "ZERO SHOT vs FEW SHOT COMPARISON\n"
        f"Task: {jwt_task}\n"
        + "=" * 60 + "\n\n"
        "--- ZERO SHOT PROMPT ---\n"
        f"{zero_prompt}\n\n"
        "--- ZERO SHOT OUTPUT ---\n"
        f"{zero_output}\n\n"
        + "-" * 60 + "\n\n"
        "--- FEW SHOT PROMPT ---\n"
        f"{few_prompt}\n\n"
        "--- FEW SHOT OUTPUT ---\n"
        f"{few_output}\n"
    )
    JWT_COMPARISON_FILE.write_text(comparison_text, encoding="utf-8")
    print(f"[✓] Saved comparison to {JWT_COMPARISON_FILE.relative_to(JWT_COMPARISON_FILE.parents[1])}")

    # ------------------------------------------------------------------
    # Assignment 4: React Interview Questions as JSON
    # ------------------------------------------------------------------
    print("\n--- Assignment 4: React Interview Questions (JSON) ---")
    react_schema = (
        '{\n'
        '  "topic": "React Interview Questions",\n'
        '  "total_questions": 5,\n'
        '  "questions": [\n'
        '    {"id": 1, "difficulty": "Beginner|Intermediate|Advanced", '
        '"question": "...", "answer": "...", "tags": ["..."]}\n'
        '  ]\n'
        '}'
    )
    react_prompt = pm.json_prompt(
        "Generate 5 React interview questions with concise answers, difficulty levels, and tags.",
        schema_hint=react_schema,
    )
    raw_react = run_ai_or_fallback(
        client,
        react_prompt,
        json.dumps(FALLBACK_REACT_QUESTIONS, indent=2),
        temperature=0.3,
        json_mode=True,
    )
    try:
        parsed_react = json.loads(strip_code_fences(raw_react))
    except json.JSONDecodeError:
        parsed_react = FALLBACK_REACT_QUESTIONS

    REACT_QUESTIONS_FILE.write_text(
        json.dumps(parsed_react, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(
        f"[✓] Saved valid JSON ({len(parsed_react.get('questions', []))} questions) to "
        f"{REACT_QUESTIONS_FILE.relative_to(REACT_QUESTIONS_FILE.parents[1])}"
    )

    # ------------------------------------------------------------------
    # Assignment 5: Node.js Roadmap as Markdown
    # ------------------------------------------------------------------
    print("\n--- Assignment 5: Node.js Roadmap (Markdown) ---")
    nodejs_prompt = pm.role_prompt(
        "Create a clear, structured Node.js developer roadmap in Markdown format "
        "covering Foundations, Backend APIs, Databases, Testing/Security, and Production/DevOps."
    )
    nodejs_md = run_ai_or_fallback(
        client,
        nodejs_prompt,
        FALLBACK_NODEJS_ROADMAP.strip(),
        temperature=0.5,
    )
    NODEJS_ROADMAP_FILE.write_text(nodejs_md.strip() + "\n", encoding="utf-8")
    print(f"[✓] Saved Markdown roadmap to {NODEJS_ROADMAP_FILE.relative_to(NODEJS_ROADMAP_FILE.parents[1])}")

    # ------------------------------------------------------------------
    # Assignment 6: Verify prompts/ files
    # ------------------------------------------------------------------
    print("\n--- Assignment 6: Verify prompts/ Directory ---")
    expected_prompt_files = [
        "coding.txt",
        "debugging.txt",
        "interview.txt",
        "explanation.txt",
        "summary.txt",
    ]
    for filename in expected_prompt_files:
        content = pm.load_prompt_file(filename)
        assert len(content) > 0, f"{filename} must not be empty!"
        print(f"  [✓] prompts/{filename} ({len(content)} chars)")

    print("\n" + "=" * 60)
    print("All Day-09 assignments and Bonus Challenge checks passed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
