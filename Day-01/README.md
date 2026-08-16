# 🚀 Day 01 - GenAI Bootcamp (Python Basics & Interview Prep)

Welcome to **Day 01** of the GenAI Bootcamp! This repository contains Python foundational practice, project implementations, assignment solutions, and key interview questions.

---

## 📁 Repository Structure

- [`main.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-01/main.py): Quote Generator using Python core concepts (List, Dictionary, Functions, If-Else, Loops).
- [`assignment_1.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-01/assignment_1.py): Solutions to Assignment 1 practice problems.
- [`README.md`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-01/README.md): Documentation and Mini Interview Questions.

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Why is Python preferred over JavaScript in AI?**

1. **Rich AI/ML Ecosystem:** Industry-standard frameworks like PyTorch, TensorFlow, NumPy, Pandas, Scikit-learn, LangChain, and Hugging Face are natively developed for Python.
2. **C/C++ Backend & Hardware Acceleration:** Python serves as an easy-to-use interface on top of optimized C/C++ and CUDA backends for high-speed computation on GPUs/TPUs.
3. **Simplicity & Readability:** Python's clean syntax allows AI engineers and researchers to focus on data, logic, and mathematics rather than language boilerplate.
4. **Community & Research Dominance:** Cutting-edge research papers and state-of-the-art model releases target Python first.

---

### **Q2. Difference between List and Tuple?**

| Feature | **List** | **Tuple** |
| :--- | :--- | :--- |
| **Mutability** | **Mutable** (items can be added, updated, or removed) | **Immutable** (cannot be modified after creation) |
| **Syntax** | Square brackets: `[1, 2, 3]` | Parentheses: `(1, 2, 3)` |
| **Memory & Speed** | Slightly slower, uses more memory | Faster and more memory-efficient |
| **Use Cases** | Dynamic collections of changing items | Fixed data, constants, dictionary keys |

```python
# List (Mutable)
my_list = [1, 2, 3]
my_list[0] = 99  # Output: [99, 2, 3]

# Tuple (Immutable)
my_tuple = (1, 2, 3)
# my_tuple[0] = 99  # Raises TypeError
```

---

### **Q3. Why use a Virtual Environment (`venv`)?**

1. **Dependency Isolation:** Prevents package version conflicts across different projects on the same machine.
2. **Clean System:** Prevents cluttering the global Python installation.
3. **Reproducibility:** Enables sharing exact package versions with others using `pip freeze > requirements.txt`.

---

### **Q4. What is List Comprehension?**

List comprehension is a compact and readable way to create a new list from an existing iterable based on a given expression and optional condition.

**Syntax:**
```python
[expression for item in iterable if condition]
```

**Example:**
```python
# Regular loop:
squares = []
for x in range(5):
    squares.append(x * x)

# List Comprehension:
squares = [x * x for x in range(5)]  # [0, 1, 4, 9, 16]

# With condition (Even squares):
even_squares = [x * x for x in range(5) if x % 2 == 0]  # [0, 4, 16]
```

---

### **Q5. Difference between Dictionary and List?**

| Feature | **List** | **Dictionary** |
| :--- | :--- | :--- |
| **Data Structure** | Ordered collection of elements | Key-Value pairs |
| **Access Method** | Accessed by zero-based integer index (`arr[0]`) | Accessed by unique key (`dict["key"]`) |
| **Lookup Time** | $O(n)$ search time for arbitrary values | $O(1)$ average search time (Hash table) |
| **Syntax** | `[item1, item2, ...]` | `{key1: val1, key2: val2, ...}` |
| **Keys / Uniqueness** | Allows duplicate elements | Keys must be unique and immutable |

```python
# List:
fruits = ["apple", "banana", "cherry"]
print(fruits[1])  # 'banana'

# Dictionary:
student = {"name": "Ambuj", "day": 1, "topic": "Python Basics"}
print(student["name"])  # 'Ambuj'
```

---

## 💻 How to Run the Scripts

```bash
# Run the Day 01 Quote Generator
python main.py

# Run the Assignment 1 solutions
python assignment_1.py
```
