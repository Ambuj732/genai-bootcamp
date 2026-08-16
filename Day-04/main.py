import asyncio
import functools
import sys
import time

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# ------------------------------------------------------------
# 1. Bonus Challenge: Async Timer Decorator (@timer)
# ------------------------------------------------------------
def timer(func):
    """
    Asynchronous decorator that logs task start, completion,
    and measures execution duration using time.perf_counter().
    """
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        task_name = func.__name__.capitalize()
        print(f"\n[+] {task_name} Task Started...")
        start_time = time.perf_counter()

        # Await the asynchronous task execution
        result = await func(*args, **kwargs)

        end_time = time.perf_counter()
        elapsed = end_time - start_time
        print(f"[OK] {task_name} Task Finished.")
        print(f"[INFO] Execution Time : {elapsed:.2f} sec")
        return result

    return wrapper


# ------------------------------------------------------------
# 2. Simulated AI Async Tasks
# ------------------------------------------------------------
@timer
async def summarize():
    """
    Simulates an LLM text summarization task taking 2 seconds.
    """
    print("    -> Generating AI text summary...")
    await asyncio.sleep(2)
    return "Summary Generated"


@timer
async def translate():
    """
    Simulates a language translation model task taking 2 seconds.
    """
    print("    -> Translating document to Hindi/Spanish...")
    await asyncio.sleep(2)
    return "Translation Completed"


@timer
async def sentiment():
    """
    Simulates a sentiment analysis model task taking 2 seconds.
    """
    print("    -> Analyzing customer feedback sentiment...")
    await asyncio.sleep(2)
    return "Sentiment Analyzed: Positive"


# ------------------------------------------------------------
# 3. Task Execution Handlers
# ------------------------------------------------------------
async def run_single_task():
    """
    Runs a single AI task (summarize).
    """
    print("\n" + "=" * 45)
    print("   RUNNING SINGLE AI TASK (Summarize)")
    print("=" * 45)
    total_start = time.perf_counter()

    await summarize()

    total_time = time.perf_counter() - total_start
    print("=" * 45)
    print(f"Total Elapsed Time: {total_time:.2f} sec")
    print("=" * 45)


async def run_multiple_tasks():
    """
    Runs all 3 AI tasks concurrently using asyncio.gather().
    Demonstrates non-blocking concurrency (takes ~2s instead of 6s).
    """
    print("\n" + "=" * 45)
    print(" RUNNING 3 AI TASKS CONCURRENTLY (gather)")
    print("=" * 45)
    total_start = time.perf_counter()

    # asyncio.gather schedules all tasks concurrently on the event loop
    results = await asyncio.gather(
        summarize(),
        translate(),
        sentiment()
    )

    total_time = time.perf_counter() - total_start
    print("=" * 45)
    print(f"Results Collected: {results}")
    print(f"Total Batch Execution Time: {total_time:.2f} sec (Concurrent)")
    print("=" * 45)


# ------------------------------------------------------------
# 4. Menu & Main Event Loop
# ------------------------------------------------------------
def display_menu():
    """
    Displays the console menu options.
    """
    print("\n" + "=" * 45)
    print("         AI TASK SIMULATOR")
    print("=" * 45)
    print("1. Run One AI Task (Summarize)")
    print("2. Run Multiple AI Tasks Concurrently")
    print("3. Exit")
    print("=" * 45)


async def async_main():
    """
    Main asynchronous loop driving the menu interface.
    """
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            await run_single_task()
        elif choice == "2":
            await run_multiple_tasks()
        elif choice == "3":
            print("\nExiting AI Task Simulator. Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please enter 1, 2, or 3.")


def main():
    """
    Entry point initializing the asyncio event loop.
    """
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
