# 🚀 Day 05 - GenAI Bootcamp (Environment Variables, Logging & Modular Architecture)

Welcome to **Day 05** of the GenAI Bootcamp! This module focuses on **Production-Ready Python Project Architecture**, covering **Environment Variable Management (`.env`)**, **Centralized Logging (`logging`)**, **Configuration Decoupling**, and building the **AI Configuration Manager** project.

---

## 📁 Repository Structure

```
Day-05/
│
├── app/
│   ├── main.py         # Main execution entry point (Imports config, settings, logger)
│   ├── config.py       # Reads & exposes core .env variables (APP_NAME, AUTHOR, MODEL)
│   ├── settings.py     # Application server settings (APP_VERSION, PORT, DEBUG)
│   ├── logger.py       # Centralized logger writing to logs/app.log and console
│   └── utils.py        # Helper formatting & diagnostic metadata utilities
│
├── logs/
│   └── app.log         # Persistent application log output (INFO, WARNING, ERROR)
│
├── assignment_5.py     # Solutions for Day 05 assignment & verification tests
├── .env                # Secret environment configurations
├── .gitignore          # Ignores venv/, logs/, .env, __pycache__/
├── requirements.txt    # Project dependencies (python-dotenv)
└── README.md           # Documentation, architecture guide & interview Q&As
```

---

## 🛠 Mini Project – AI Configuration Manager

### **Overview**
The **AI Configuration Manager** demonstrates the industry-standard **Twelve-Factor App** methodology for separating configuration from code. Sensitive parameters and model identifiers are stored in a `.env` file, loaded via `python-dotenv`, and tracked with structured timestamps in `logs/app.log`.

---

## 📚 Assignment 5 Solutions Summary

| # | Problem | Concept Used | Function / Implementation |
| :--- | :--- | :--- | :--- |
| **1** | `.gitignore` Setup | Git Version Control / Security | [`.gitignore`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/.gitignore) (`venv/`, `logs/`, `.env`, `__pycache__/`) |
| **2** | `settings.py` | Environment Settings / Modularity | [`app/settings.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/app/settings.py) (`APP_VERSION`, `PORT`, `DEBUG`) |
| **3** | Multi-level Logging | Python `logging` (INFO, WARNING, ERROR) | Recorded in [`logs/app.log`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/logs/app.log) via [`app/logger.py`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/app/logger.py) |
| **4** | Dependencies File | Package Management | [`requirements.txt`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/requirements.txt) (`python-dotenv>=1.0.0`) |
| **5** | Concept Explanations | venv, pip, requirements.txt, .env, logging | [`CONCEPTS_EXPLANATION`](file:///c:/Users/satya/Documents/GitHub/genai-bootcamp/Day-05/assignment_5.py#L76-L103) |

---

## 🎯 Mini Interview Questions & Answers

### **Q1. Why should API keys never be hardcoded?**

1. **Security Vulnerabilities:** Hardcoding API keys (e.g. `OPENAI_API_KEY = "sk-..."`) risks exposing secrets if code is committed to public Git repositories (GitHub, GitLab), leading to unauthorized API usage and billing theft.
2. **Environment Inflexibility:** Different environments (Development, Staging, Production) require different keys; hardcoding makes switching environments difficult without modifying source code.
3. **Key Rotation & Revocation:** When an API key expires or is compromised, you can update `.env` or cloud secret managers instantly without rebuilding or redeploying code.

---

### **Q2. Difference between `.env` and `config.py`?**

| Feature | `.env` File | `config.py` File |
| :--- | :--- | :--- |
| **Nature** | Plain text file containing raw Key-Value pairs. | Python script (`.py`) containing executable logic. |
| **Version Control** | **Never committed** to Git (added to `.gitignore`). | **Committed** to Git repository. |
| **Purpose** | Stores environment-specific secrets & variables. | Reads `.env`, validates types, provides defaults, and exposes constants. |
| **Syntax** | `KEY=VALUE` (No Python syntax/types). | `PORT: int = int(os.getenv("PORT", 8000))` |

```python
# .env -> RAW DATA
MODEL=gpt-4.1

# config.py -> PYTHON CODE THAT PROCESSES THE DATA
import os
from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("MODEL", "gpt-4o-mini")
```

---

### **Q3. Why do companies use `requirements.txt`?**

1. **Deterministic Reproducibility:** Guarantees that every developer on the team and production CI/CD servers use identical library versions, eliminating "works on my machine" issues.
2. **Automated Deployments:** Cloud platforms (AWS, GCP, Azure, Docker, Vercel) automatically parse `requirements.txt` during build phases to install dependencies.
3. **Vulnerability Tracking:** Enables automated security scanning tools (Dependabot, Snyk) to identify vulnerable outdated packages.

```bash
# Export active environment dependencies:
pip freeze > requirements.txt

# Install all project dependencies on another machine:
pip install -r requirements.txt
```

---

### **Q4. Difference between `print()` and `logging`?**

| Feature | `print()` | `logging` Module |
| :--- | :--- | :--- |
| **Severity Levels** | None (All output is treated identically). | **5 Levels:** `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`. |
| **Destination** | Standard Console Output (`stdout`) only. | Console, Persistent Files (`app.log`), Remote Log Servers, CloudWatch. |
| **Metadata** | Prints only the passed text string. | Automatically attaches **timestamps**, line numbers, module name, log level. |
| **Production Control** | Cannot be toggled off without deleting code. | Can adjust log level globally (e.g. show `INFO` in dev, `ERROR` in prod). |

```python
# print() - Basic:
print("Database connected")

# logging - Production Grade:
import logging
logging.info("Database connected successfully at port %d", 5432)
# Output: 2026-08-16 21:18:35 | INFO | db_client | Database connected successfully at port 5432
```

---

### **Q5. Why should `venv` (Virtual Environment) be added to `.gitignore`?**

1. **Massive File Size:** A `venv` folder contains thousands of binaries and third-party libraries (often hundreds of MBs/GBs), bloating the Git repo.
2. **Platform Specificity:** Pre-compiled C/C++ binaries inside `venv` are specific to your operating system (e.g., Windows `.dll`/`.exe` vs Linux `.so`). Committing them breaks the project on other OSs.
3. **Redundancy:** Dependencies are already tracked in `requirements.txt`. Anyone can recreate the environment in seconds via `python -m venv venv && pip install -r requirements.txt`.

---

## 💻 How to Run the Scripts

```bash
# Navigate to Day-05 folder
cd Day-05

# Run the AI Configuration Manager Mini Project
python app/main.py

# Run Day 05 Assignment & Verification Script
python assignment_5.py
```
