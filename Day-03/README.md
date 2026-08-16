# 🚀 Day 03 - GenAI Bootcamp (OOP, Inheritance, JSON & API Integration)

Welcome to **Day 03** of the GenAI Bootcamp! This module focuses on Object-Oriented Programming (**OOP**), **Inheritance & Composition**, **JSON Handling**, **REST API Requests**, and building a modular **AI User Manager** console application.

---

## 📁 Repository Structure

- [`main.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/main.py): Mini Project – AI User Manager console application with `User` & `AIEngineer` classes.
- [`assignment_3.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py): Solutions for Day 03 assignments (`Car`, `Bike`, JSON conversion, `student.json`, and API call with `requests`).
- [`users.json`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/users.json): Persistent JSON file storing user and AI engineer profiles.
- [`student.json`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/student.json): Sample dataset for JSON read assignment.
- [`README.md`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/README.md): Documentation, architectural details, and key interview prep questions.

---

## 🛠 Mini Project – AI User Manager

### **Overview**
The **AI User Manager** is an interactive console application that models users using OOP principles and allows adding, viewing, saving, and loading user profiles with persistent JSON storage.

### **OOP & Core Concepts Implemented**
1. **Base Class & Constructor (`class User`):**
   - Encapsulates `name`, `experience`, and `skills` properties.
   - Initialized via `__init__(self, name, experience, skills)`.
2. **🎯 Bonus Challenge: Inheritance & Method Overriding (`class AIEngineer(User)`):**
   - Inherits all base properties from `User` using `super().__init__(name, experience, skills)`.
   - Adds extra property: `favorite_llm` (e.g., *GPT-4.1*, *Claude*, *Gemini*, *Llama*).
   - **Overrides `display()`** to show the favorite LLM.
   - **Overrides `to_dict()`** to persist `favorite_llm` and role into JSON.
3. **Polymorphic Serialization & Deserialization:**
   - **`json.dump()`**: Saves active `User` and `AIEngineer` objects into `users.json` with pretty-printed indentation (`indent=4`).
   - **`json.load()` / `from_dict()`**: Factory method automatically detects role/fields and instantiates appropriate subclasses dynamically.
4. **Exception Handling:**
   - Handles `FileNotFoundError` when `users.json` doesn't exist yet.
   - Handles `json.JSONDecodeError` for corrupted or empty JSON files.
   - Handles `ValueError` for non-integer experience inputs.

---

## 📚 Assignment 3 Solutions Summary

| # | Problem | Concept Used | Function / Implementation |
| :--- | :--- | :--- | :--- |
| **1** | Car Class | OOP Class, `__init__`, Methods | [`Car`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L7-L21) |
| **2** | Vehicle → Bike | OOP Inheritance (`super()`) | [`Vehicle`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L26-L39) & [`Bike`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L42-L57) |
| **3** | Dict to JSON | `json.dumps()` serialization | [`convert_dict_to_json()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L62-L68) |
| **4** | Read `student.json` | `json.load()` deserialization | [`read_and_print_students()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L73-L101) |
| **5** | Fetch API Data | HTTP GET with `requests` | [`fetch_todo_title()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-03/assignment_3.py#L106-L123) |

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Difference between Class and Object?**

| Feature | **Class** | **Object** |
| :--- | :--- | :--- |
| **Definition** | A blueprint/template that defines attributes and behaviors. | A specific instance created from the class blueprint. |
| **Memory** | Does not allocate memory when defined. | Allocates memory on the heap when instantiated. |
| **Analogy** | Architectural house blueprint. | The actual physical house built using that blueprint. |
| **Example** | `class User: ...` | `user1 = User("Ambuj", 2, ["Python"])` |

```python
# Class (Blueprint):
class PromptTemplate:
    def __init__(self, template: str):
        self.template = template

# Object (Instance):
qa_prompt = PromptTemplate("Answer the question: {query}")
```

---

### **Q2. Why do we use `__init__()`?**

1. **Constructor Method:** In Python, `__init__()` is the initializer method automatically invoked whenever a new instance/object of a class is created.
2. **State Initialization:** It assigns initial values to object instance variables (`self.name = name`).
3. **Parameter Passing:** Allows users to configure objects dynamically at the time of creation.

```python
class LLMClient:
    def __init__(self, model_name: str, temperature: float = 0.7):
        self.model_name = model_name
        self.temperature = temperature

# Automatically triggers __init__:
client = LLMClient(model_name="gemini-1.5-pro", temperature=0.2)
```

---

### **Q3. Difference between Inheritance and Composition? ("is-a" vs "has-a")**

| Feature | **Inheritance ("is-a" relationship)** | **Composition ("has-a" relationship)** |
| :--- | :--- | :--- |
| **Concept** | A child class inherits properties and methods from a parent class. | A class contains instances of other classes as its attributes. |
| **Coupling** | **Tight coupling** (changes in parent affect all children). | **Loose coupling** (components are modular and swappable). |
| **Design Rule** | Used when a class is truly a specialized subtype of another. | Preferred in modern software design ("Favor composition over inheritance"). |
| **Example** | `AIEngineer` **is a** `User`. | A `ChatBot` **has an** `LLMClient` and **has a** `MemoryBuffer`. |

```python
# Inheritance ("is-a"):
class User:
    def __init__(self, name):
        self.name = name

class AIEngineer(User):  # AIEngineer IS A User
    def __init__(self, name, model):
        super().__init__(name)
        self.model = model

# Composition ("has-a"):
class VectorStore:
    def search(self, query): pass

class RAGPipeline:       # RAGPipeline HAS A VectorStore
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
```

---

### **Q4. Difference between `json.loads()` and `json.dumps()`?**

| Feature | `json.loads()` | `json.dumps()` |
| :--- | :--- | :--- |
| **Full Name** | **Load String** (Deserialization) | **Dump String** (Serialization) |
| **Input** | JSON-formatted **string** (`str`). | Python **object** (`dict`, `list`, etc.). |
| **Output** | Python **dictionary/list**. | JSON-formatted **string** (`str`). |
| **Use Case** | Parsing API response text into Python data. | Converting Python data into JSON string for sending over HTTP. |

> **Note on `load` vs `loads`:**
> - `json.load(f)` reads directly from a **file stream**.
> - `json.loads(s)` parses from a **string variable**.

```python
import json

# json.dumps() -> Python dict to JSON String
py_dict = {"name": "Ambuj", "role": "AI Engineer"}
json_str = json.dumps(py_dict)       # '{"name": "Ambuj", "role": "AI Engineer"}'

# json.loads() -> JSON String to Python dict
recovered_dict = json.loads(json_str) # {'name': 'Ambuj', 'role': 'AI Engineer'}
```

---

### **Q5. Difference between `GET` and `POST` HTTP requests?**

| Feature | **GET Request** | **POST Request** |
| :--- | :--- | :--- |
| **Primary Purpose** | **Retrieves/fetches** data from the server. | **Submits/sends** data to the server to create or process resources. |
| **Data Transmission** | Sent via URL Query Parameters (`?id=123`). | Sent securely inside the **Request Body** (payload). |
| **Idempotency** | **Idempotent** (Calling multiple times does not alter server state). | **Non-idempotent** (Calling multiple times creates multiple resources). |
| **Caching & Bookmarking** | Can be cached and bookmarked. | Cannot be cached by default. |
| **AI / API Example** | Fetching model info / status (`GET /v1/models`). | Sending prompt/chat history to generate a response (`POST /v1/chat/completions`). |

```python
import requests

# GET Example (Fetch data):
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
print(response.json())

# POST Example (Send prompt payload to an API):
payload = {"prompt": "Explain RAG architecture", "temperature": 0.5}
# response = requests.post("https://api.example.com/generate", json=payload)
```

---

## 💻 How to Run the Scripts

```bash
# Navigate to Day-03 folder
cd Day-03

# Run the AI User Manager Mini Project
python main.py

# Run Day 03 Assignment Solutions
python assignment_3.py
```
