import asyncio
import functools
import time

# ============================================================
# Assignment 4 - Python Advanced: Generators, Decorators,
# Type Hints & Asyncio Concurrency
# ============================================================


# ------------------------------------------------------------
# 1. Generator: First 20 Even Numbers using yield
# ------------------------------------------------------------
def even_numbers():
    """
    Generator function that yields the first 20 even numbers (2, 4, 6, ..., 40).
    Uses 'yield' to produce values lazily on demand.
    """
    count = 0
    current = 2
    while count < 20:
        yield current
        current += 2
        count += 1


# ------------------------------------------------------------
# 2. Decorator: @welcome
# ------------------------------------------------------------
def welcome(func):
    """
    Decorator that prints 'Welcome' before executing the wrapped function
    and 'Thank You' after completion.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Welcome")
        result = func(*args, **kwargs)
        print("Thank You")
        return result

    return wrapper


@welcome
def greet(name: str):
    """
    Greets a person by name.
    """
    print(f"Hello {name}")


# ------------------------------------------------------------
# 3. Type Hints: multiply function
# ------------------------------------------------------------
def multiply(a: int, b: int) -> int:
    """
    Multiplies two integers and returns the integer result.
    Demonstrates Python Type Annotations.
    """
    return a * b


# ------------------------------------------------------------
# 4. Async Concurrency: Run 3 Async Functions with asyncio.gather()
# ------------------------------------------------------------
async def fetch_user_data():
    print("  [Task 1] Fetching user profile data...")
    await asyncio.sleep(1)
    return {"user_id": 101, "name": "Ambuj"}


async def fetch_model_weights():
    print("  [Task 2] Loading AI model embeddings...")
    await asyncio.sleep(1)
    return {"model": "text-embedding-3-small", "dim": 1536}


async def fetch_chat_history():
    print("  [Task 3] Retrieving conversation context...")
    await asyncio.sleep(1)
    return ["Hello", "How can I help you?"]


async def run_async_tasks():
    """
    Executes all 3 async functions concurrently using asyncio.gather().
    """
    print("\n--- 4. Running 3 Async Functions with asyncio.gather() ---")
    start = time.perf_counter()

    # All 3 coroutines run concurrently
    user, model, history = await asyncio.gather(
        fetch_user_data(),
        fetch_model_weights(),
        fetch_chat_history()
    )

    elapsed = time.perf_counter() - start
    print(f"User Data    : {user}")
    print(f"Model Info   : {model}")
    print(f"Chat History : {history}")
    print(f"All 3 tasks finished concurrently in {elapsed:.2f} seconds (Sequential would take ~3s)!\n")


# ------------------------------------------------------------
# 5. Core Concepts Summary (2-3 Lines Each)
# ------------------------------------------------------------
CONCEPTS_EXPLANATION = {
    "Iterator": (
        "An Iterator is an object that enables sequential traversal through a collection "
        "using the __next__() method, producing one item at a time until StopIteration is raised."
    ),
    "Generator": (
        "A Generator is a special function written with the 'yield' keyword that returns an iterator. "
        "It produces values lazily on-the-fly, saving massive memory compared to generating entire lists at once."
    ),
    "Decorator": (
        "A Decorator is a higher-order function that takes another function as input and extends or modifies "
        "its behavior (e.g. logging, timing, authentication) without modifying the original function's code."
    ),
    "Async (Asynchronous)": (
        "Asynchronous programming allows cooperative multitasking using an event loop and non-blocking I/O (async/await). "
        "While one task waits (e.g., API/database response), the CPU processes other tasks concurrently without blocking the thread."
    ),
    "Type Hint": (
        "Type hints (PEP 484) are static type annotations added to variables, function parameters, and return values. "
        "They make code self-documenting, catch bugs early in IDEs/linters (like mypy), and improve maintainability."
    )
}


# ============================================================
# Demonstration with Assignment Examples
# ============================================================
def main():
    print("=" * 55)
    print("Day 04 - Assignment Solutions Demonstration")
    print("=" * 55)

    # 1. Generator
    print("\n--- 1. Generator: First 20 Even Numbers ---")
    evens = list(even_numbers())
    print(f"Generated {len(evens)} even numbers:")
    print(evens)

    # 2. Decorator
    print("\n--- 2. Decorator: @welcome Output ---")
    greet("Ambuj")

    # 3. Type Hints
    print("\n--- 3. Type Hinted Multiply ---")
    result = multiply(6, 7)
    print(f"multiply(6, 7) -> {result} (Type: {type(result).__name__})")

    # 4. Async Concurrency
    asyncio.run(run_async_tasks())

    # 5. Concept Explanations
    print("=" * 55)
    print("--- 5. Core Concepts Explained ---")
    print("=" * 55)
    for concept, explanation in CONCEPTS_EXPLANATION.items():
        print(f"\n* {concept}:")
        print(f"  {explanation}")
    print("\n" + "=" * 55)


if __name__ == "__main__":
    main()
