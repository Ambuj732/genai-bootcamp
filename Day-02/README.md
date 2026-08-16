# 🚀 Day 02 - GenAI Bootcamp (File Handling, Exception Handling & Mini Project)

Welcome to **Day 02** of the GenAI Bootcamp! This module covers core Python concepts including **File Handling**, **Exception Handling**, **Functions (`*args`, `lambda`)**, and **Control Flow Loops** by building a console-based **AI Notes Manager** and solving foundational assignments.

---

## 📁 Repository Structure

- [`main.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/main.py): Mini Project – AI Notes Manager console application with file I/O and error handling.
- [`assignment_2.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py): Complete solutions for Day 02 assignment problems.
- [`notes.txt`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/notes.txt): Storage file where user notes are appended, viewed, and cleared.
- [`student.txt`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/student.txt): File generated during assignment 4 demonstrating reading and writing records.
- [`README.md`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/README.md): Documentation, architectural details, and key interview prep questions.

---

## 🛠 Mini Project – AI Notes Manager

### **Overview**
The **AI Notes Manager** is an interactive, menu-driven CLI tool that allows users to record, review, and clear their notes across sessions. Data is persistently stored in `notes.txt`.

### **Features & Concepts Used**
1. **Menu Loop:** Uses a `while True` loop to keep the application interactive until the user explicitly selects **Exit (3)**.
2. **Add Note (Option 1):** Opens `notes.txt` in **Append mode (`'a'`)** so existing notes are preserved.
3. **View Notes (Option 2):** Opens `notes.txt` in **Read mode (`'r'`)** and displays all saved notes in a clean numbered list.
4. **Exit (Option 3):** Gracefully exits the application loop.
5. **Delete All Notes (Option 4 - Bonus Feature):** Opens `notes.txt` in **Write mode (`'w'`)** to clear all content after asking for user confirmation.
6. **Exception Handling:** Protects against `FileNotFoundError`, `IOError`, and unexpected runtime errors using `try...except` blocks.
7. **Context Managers (`with` statement):** Ensures file streams are automatically closed and flushed even if exceptions occur.

---

## 📚 Assignment 2 Solutions Summary

| # | Problem | Concept Used | Function / Implementation |
| :--- | :--- | :--- | :--- |
| **1** | Factorial | Loops & Recursion / Validation | [`factorial(n)`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py#L10-L24) |
| **2** | Average of any integers | Variable arguments `*args` | [`calculate_average(*args)`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py#L29-L37) |
| **3** | Sort Employees by salary | `lambda` with `sorted()` | [`sort_employees_by_salary(employees)`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py#L42-L48) |
| **4** | Write & Read `student.txt` | File Handling (`'w'` and `'r'`) | [`handle_student_records()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py#L53-L76) |
| **5** | Division by Zero | `try...except ZeroDivisionError` | [`safe_divide(a, b)`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-02/assignment_2.py#L81-L96) |

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Difference between `return` and `print`?**

| Feature | `return` | `print()` |
| :--- | :--- | :--- |
| **Purpose** | Sends a value back to the caller from a function. | Outputs text/data to the console/terminal for human view. |
| **Program Flow** | Terminates function execution immediately. | Continues execution of subsequent lines. |
| **Data Usability** | Returned value can be stored in a variable, passed to another function, or used in computations. | Output cannot be used or captured in variables (evaluates to `None`). |

```python
# return example:
def add(a, b):
    return a + b

total = add(5, 3)  # total stores 8
print(total * 2)   # 16

# print example:
def display_sum(a, b):
    print(a + b)

val = display_sum(5, 3)  # Prints 8 to console
print(val)               # None (cannot be reused in calculations)
```

---

### **Q2. Why use `with open()` instead of `open()`?**

1. **Automatic Resource Cleanup:** `with open(...)` creates a **Context Manager** that guarantees the file is properly closed immediately when the block finishes.
2. **Exception Safety:** Even if an unhandled error occurs inside the `with` block, Python ensures file descriptors are released and buffers flushed.
3. **Eliminates Manual Errors:** Avoids having to write explicit `file.close()` statements or nested `try...finally` blocks.

```python
# ❌ Risky (file may remain open if error happens before close):
f = open("data.txt", "r")
content = f.read()
f.close()

# ✅ Recommended (Pythonic & Safe):
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
# Automatically closed here!
```

---

### **Q3. Difference between `*args` and `**kwargs`?**

| Feature | `*args` | `**kwargs` |
| :--- | :--- | :--- |
| **Name** | Arbitrary Positional Arguments | Arbitrary Keyword Arguments |
| **Data Type Received** | **Tuple** | **Dictionary** (`key: value`) |
| **Syntax Usage** | Single asterisk `*` | Double asterisk `**` |
| **Call Example** | `func(1, 2, 3)` | `func(name="Ambuj", role="AI Engineer")` |

```python
def demo_func(*args, **kwargs):
    print("args (Tuple):", args)
    print("kwargs (Dict):", kwargs)

demo_func(10, 20, 30, name="Ambuj", topic="GenAI")
# Output:
# args (Tuple): (10, 20, 30)
# kwargs (Dict): {'name': 'Ambuj', 'topic': 'GenAI'}
```

---

### **Q4. Why do we use Exception Handling?**

1. **Prevents Abrupt Crashes:** Intercepts runtime errors gracefully (e.g. missing files, invalid user inputs, division by zero) without terminating the entire application.
2. **Informative User Feedback:** Allows showing friendly error messages instead of raw tracebacks.
3. **Guaranteed Cleanup:** Using `finally` blocks ensures critical resources (DB connections, open sockets, file handles) are properly closed.
4. **Robust Production Systems:** Essential in AI pipelines and APIs where network timeouts, malformed API responses, or missing keys must be handled without stopping services.

```python
try:
    num = int(input("Enter number: "))
    result = 100 / num
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Please enter a valid integer.")
else:
    print(f"Result: {result}")
finally:
    print("Execution completed.")
```

---

### **Q5. Difference between a Module and a Package?**

| Feature | **Module** | **Package** |
| :--- | :--- | :--- |
| **Definition** | A single Python file (`.py`) containing functions, classes, and variables. | A directory containing multiple Python modules and sub-packages. |
| **Identification** | Any `.py` file (e.g., `math_utils.py`). | A directory that typically includes an `__init__.py` file. |
| **Hierarchy** | Component level (single file). | Namespace/Library level (folder container). |
| **Import Example** | `import math_utils` or `from math_utils import add` | `import my_package.math_utils` or `from langchain.chains import LLMChain` |

```
# Package Structure:
my_ai_package/          <-- PACKAGE
│── __init__.py
│── prompt_builder.py   <-- MODULE
└── model_runner.py     <-- MODULE
```

---

## 💻 How to Run the Scripts

```bash
# Navigate to Day-02 folder
cd Day-02

# Run the AI Notes Manager Mini Project
python main.py

# Run Assignment 2 Solutions
python assignment_2.py
```
