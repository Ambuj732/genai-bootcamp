# 🚀 Day 04 - GenAI Bootcamp (Asyncio, Generators, Decorators & Type Hints)

Welcome to **Day 04** of the GenAI Bootcamp! This module explores advanced Python programming for modern AI engineering, including **Async/Await Concurrency**, **Custom Decorators**, **Memory-efficient Generators**, **Type Hints**, and building the **AI Task Simulator** mini project.

---

## 📁 Repository Structure

- [`main.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/main.py): Mini Project – AI Task Simulator console app with `@timer` decorator and `asyncio.gather()`.
- [`assignment_4.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py): Solutions for Day 04 assignments (Generators, Decorators, Type Hints, Async Concurrency, Concept Definitions).
- [`README.md`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/README.md): Comprehensive documentation, architecture breakdown, and interview Q&As.

---

## 🛠 Mini Project – AI Task Simulator

### **Overview**
The **AI Task Simulator** simulates asynchronous execution of multiple AI model tasks (such as text summarization, language translation, and sentiment analysis). It demonstrates how non-blocking I/O drastically cuts total execution time using `asyncio.gather()`.

### **Key Components**
1. **Async Tasks:**
   - `summarize()`: 2-second simulated LLM summarization.
   - `translate()`: 2-second simulated neural translation.
   - `sentiment()`: 2-second simulated sentiment classification.
2. **⭐⭐⭐⭐⭐ Bonus Challenge: `@timer` Async Decorator:**
   - Wraps coroutines using `functools.wraps`.
   - Logs start, completion, and exact execution duration (`time.perf_counter()`).
3. **Concurrency (`asyncio.gather`):**
   - Sequential execution of 3 tasks: **~6.0 seconds**.
   - Concurrent execution via `asyncio.gather()`: **~2.0 seconds** (3x speedup!).

```python
@timer
async def summarize():
    await asyncio.sleep(2)
    return "Summary Generated"
```

---

## 📚 Assignment 4 Solutions Summary

| # | Problem | Concept Used | Function / Implementation |
| :--- | :--- | :--- | :--- |
| **1** | Even Numbers Generator | `yield` keyword / Lazy Evaluation | [`even_numbers()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L12-L24) |
| **2** | `@welcome` Decorator | Higher-Order Functions / Closures | [`welcome()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L29-L43) & [`greet()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L46-L51) |
| **3** | Type-Hinted Multiply | PEP 484 Type Annotations | [`multiply(a: int, b: int) -> int`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L56-L62) |
| **4** | 3 Async Functions | `asyncio.gather()` Concurrency | [`run_async_tasks()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L85-L102) |
| **5** | Concept Explanations | Iterators, Generators, Decorators, Async, Type Hints | [`CONCEPTS_EXPLANATION`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-04/assignment_4.py#L107-L130) |

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Difference between `return` and `yield`?**

| Feature | `return` | `yield` |
| :--- | :--- | :--- |
| **Function Type** | Normal Python function. | **Generator** function. |
| **Execution State** | Terminates function and clears local state/variables from stack. | **Pauses** function, preserves state/variables, and resumes on next call. |
| **Values Produced** | Returns a single value once. | Yields a stream/sequence of values on-demand over multiple iterations. |
| **Memory Efficiency** | Stores entire dataset in memory (e.g. list). | $O(1)$ memory usage (lazy evaluation). |

```python
# return (Loads entire list into RAM):
def get_numbers():
    return [1, 2, 3]

# yield (Generates items on-the-fly):
def get_numbers_gen():
    yield 1
    yield 2
    yield 3
```

---

### **Q2. What problem do decorators solve?**

1. **Eliminate Boilerplate (DRY Principle):** Allows cross-cutting concerns (logging, timing/profiling, authentication, rate limiting, error catching) to be written once and reused across hundreds of functions.
2. **Separation of Concerns:** Keeps the core business/AI logic clean without cluttering it with measurement or verification code.
3. **Non-Invasive Modification:** Enhances or alters a function's behavior without modifying the function's internal source code.

```python
# Clean application of timing without altering internal function code:
@timer
@authenticate
async def call_gemini_api(prompt: str):
    ...
```

---

### **Q3. Difference between `time.sleep()` and `asyncio.sleep()`?**

| Feature | `time.sleep(seconds)` | `asyncio.sleep(seconds)` |
| :--- | :--- | :--- |
| **Blocking Nature** | **Synchronous / Blocking**. | **Asynchronous / Non-blocking**. |
| **Thread Impact** | Freezes the entire OS thread; no other code can run in that process. | Yields control back to the **Event Loop**, allowing other tasks to run. |
| **Usage Context** | Standard synchronous scripts, simple delays. | Async functions (`await asyncio.sleep(...)`) in concurrent apps. |
| **Performance with 3 tasks (2s each)** | Takes **6.0 seconds** (sequential). | Takes **2.0 seconds** with `asyncio.gather()` (concurrent). |

---

### **Q4. When should you use async programming?**

1. **I/O-Bound Operations (High Network/Disk Latency):**
   - Calling external LLM APIs (e.g. OpenAI, Anthropic, Gemini).
   - Database queries, vector search indexing, or web scraping.
   - Microservices communicating over HTTP/gRPC.
2. **High-Concurrency Servers:**
   - Web APIs (FastAPI, aiohttp) handling thousands of simultaneous user connections on a single server thread.
3. **When NOT to use Async:**
   - **CPU-Bound Tasks** (heavy mathematical computations, matrix multiplications, local model inference). Use `multiprocessing` or GPU acceleration for CPU-bound tasks.

---

### **Q5. Why are type hints useful in large projects?**

1. **Early Bug Detection:** Static analysis tools (like `mypy` or Pyright) catch type mismatch errors before code reaches production.
2. **Superior IDE Autocomplete & Refactoring:** Provides IDEs (VS Code, Antigravity IDE) with precise type information for intelligent autocomplete and safe renaming.
3. **Self-Documenting Codebase:** Developers and AI agents can understand function contracts (expected arguments and return types) without inspecting internal implementation.
4. **Essential for Pydantic / FastAPI:** Modern AI libraries (Pydantic, LangChain, Instructor) rely on type hints for automatic request validation, serialization, and OpenAPI schema generation.

```python
from typing import List, Optional

def query_vector_db(query: str, top_k: int = 5) -> List[dict]:
    ...
```

---

## 💻 How to Run the Scripts

```bash
# Navigate to Day-04 folder
cd Day-04

# Run the AI Task Simulator Mini Project
python main.py

# Run Day 04 Assignment Solutions
python assignment_4.py
```
