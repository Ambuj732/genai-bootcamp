# 🚀 Day 06 - GenAI Bootcamp (REST API Client, HTTP Methods & Requests)

Welcome to **Day 06** of the GenAI Bootcamp! This module covers **RESTful API Consumption**, **HTTP Request Methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`)**, building an **OpenAI-style SDK `APIClient`**, and creating the **AI User API Explorer** mini project.

---

## 📁 Repository Structure

```
Day-06/
│
├── api_client.py       # Modular APIClient class (OpenAI SDK style) with timeout & error handling
├── main.py             # Interactive AI User API Explorer console application
├── assignment_6.py     # Solutions for Day 06 assignments (GET /posts, POST /todos, PATCH, DELETE)
├── requirements.txt    # Project dependencies (requests)
└── README.md           # Documentation, architecture guide & interview Q&As
```

---

## 🛠 Mini Project – AI User API Explorer

### **Overview**
The **AI User API Explorer** is a menu-driven console tool that interacts with `https://jsonplaceholder.typicode.com/users` to perform end-to-end CRUD operations.

### **Menu Operations**
1. **View All Users (`GET /users`):** Displays a formatted table of all users with `ID`, `Name`, and `Email`.
2. **View User By ID (`GET /users/{id}`):** Prompts for User ID and retrieves `Name`, `Company`, and `Website`.
3. **Create User (`POST /users`):** Sends a JSON payload (e.g. `{"name": "Ambuj", "email": "ambuj@gmail.com"}`) and confirms `201 Created`.
4. **Update User (`PATCH /users/{id}`):** Partially updates the user's email address and returns the updated representation.
5. **Delete User (`DELETE /users/{id}`):** Deletes the user resource and displays `204 Success`.
6. **Exit:** Gracefully terminates the application.

---

## ⭐ Bonus Challenge – `APIClient` Class ([`Day-06/api_client.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/api_client.py))

Structured similarly to the official **OpenAI Python SDK**, `APIClient` encapsulates:
- `BASE_URL` inside the constructor.
- Reusable `requests.Session` with default JSON headers.
- Methods: `get()`, `post()`, `patch()`, `delete()`.
- Built-in `timeout` and centralized exception handling (`requests.Timeout`, `requests.HTTPError`, `requests.RequestException`).

```python
from api_client import APIClient

client = APIClient(base_url="https://jsonplaceholder.typicode.com", timeout=10)

# GET
users = client.get("/users").json()

# POST
new_user = client.post("/users", json={"name": "Ambuj", "email": "ambuj@gmail.com"}).json()

# PATCH
updated = client.patch("/users/1", json={"email": "new_email@ai.com"}).json()

# DELETE
client.delete("/users/1")
```

---

## 📚 Assignment 6 Solutions Summary

| # | Problem | Concept Used | Function / Implementation |
| :--- | :--- | :--- | :--- |
| **1** | First 5 Post Titles | `GET /posts` + List Slicing | [`get_first_five_posts()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/assignment_6.py#L13-L30) |
| **2** | Create New Todo | `POST /todos` + JSON Payload | [`create_todo()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/assignment_6.py#L35-L54) |
| **3** | Update Todo Title | `PATCH /todos/{id}` | [`update_todo_title()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/assignment_6.py#L59-L78) |
| **4** | Delete Todo | `DELETE /todos/{id}` | [`delete_todo()`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/assignment_6.py#L83-L101) |
| **5** | HTTP Methods Summary | GET, POST, PUT, PATCH, DELETE | [`HTTP_METHODS_EXPLANATION`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-06/assignment_6.py#L106-L128) |

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Difference between HTTP and HTTPS?**

| Feature | **HTTP (Hypertext Transfer Protocol)** | **HTTPS (HTTP Secure)** |
| :--- | :--- | :--- |
| **Security** | Transmits data in **plain text** (vulnerable to interception/Man-in-the-Middle attacks). | Encrypts all traffic using **TLS/SSL encryption**. |
| **Default Port** | Port `80` | Port `443` |
| **Certificates** | Requires no digital certificate. | Requires an SSL/TLS Certificate verified by a Certificate Authority (CA). |
| **AI / Production** | Unsuitable for API keys or private user prompts. | **Mandatory** for all AI APIs (OpenAI, Anthropic, Gemini). |

---

### **Q2. Difference between REST API and GraphQL?**

| Feature | **REST API** | **GraphQL** |
| :--- | :--- | :--- |
| **Architecture** | Endpoint-driven (Multiple URLs for different resources, e.g. `/users`, `/posts`). | Query-driven (Single `/graphql` endpoint for all data operations). |
| **Data Fetching** | Fixed response structure; often causes **Over-fetching** (too much data) or **Under-fetching** (requires multiple calls). | Client requests **exact fields needed** in a single query payload. |
| **Methods** | Uses standard HTTP verbs (`GET`, `POST`, `PUT`, `DELETE`). | Typically uses only `POST` requests with a GraphQL query body. |

---

### **Q3. Difference between PUT and PATCH?**

| Feature | `PUT` | `PATCH` |
| :--- | :--- | :--- |
| **Update Scope** | **Complete Replacement** of the target resource. | **Partial Modification** of specified fields only. |
| **Missing Fields** | Unspecified fields are often overwritten with `null` or schema defaults. | Unspecified fields remain untouched and retain existing values. |
| **Idempotency** | **Idempotent** (Calling PUT with the same payload produces the same result). | Can be **non-idempotent** depending on implementation. |
| **Example** | Sending `{ "id": 1, "name": "Ambuj", "email": "a@a.com" }` replaces the whole document. | Sending `{ "email": "new@a.com" }` modifies only the email. |

---

### **Q4. Why should `timeout` always be used in HTTP requests?**

1. **Prevents Indefinite Freezes:** By default, `requests` has **no timeout**. If a remote server hangs or drops packets, your Python thread will block forever.
2. **Cascading Failure Protection:** In microservices and AI agent pipelines, a hanging external API call will exhaust server worker threads and crash your entire service.
3. **Resilient Retries & Fallbacks:** Specifying a timeout (e.g. `timeout=10`) allows catching `requests.Timeout` and executing fallbacks or retries gracefully.

```python
# ❌ Dangerous (can hang indefinitely):
response = requests.get("https://api.example.com")

# ✅ Production-Grade:
try:
    response = requests.get("https://api.example.com", timeout=5)
except requests.Timeout:
    print("Remote server took too long to respond.")
```

---

### **Q5. Difference between `response.text` and `response.json()`?**

| Feature | `response.text` | `response.json()` |
| :--- | :--- | :--- |
| **Return Type** | Python string (**`str`**). | Python data structure (**`dict`** or **`list`**). |
| **Decoding** | Decodes raw HTTP response bytes into string based on HTTP headers/encoding. | Automatically parses the JSON string into Python native types (`json.loads()`). |
| **Error Handling** | Always succeeds if bytes can be decoded to text. | Raises `requests.exceptions.JSONDecodeError` if response is not valid JSON. |

```python
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print(type(response.text))    # <class 'str'>
print(type(response.json()))    # <class 'dict'>
print(response.json()["title"]) # Direct dictionary key access!
```

---

## 💻 How to Run the Scripts

```bash
# 1. Navigate to Day-06 folder
cd Day-06

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the AI User API Explorer Mini Project
python main.py

# 4. Run Day 06 Assignment Solutions
python assignment_6.py
```
