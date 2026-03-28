# Project Anvil Dataset – my-dataset

##  Overview

This repository contains a collection of **10 programming tasks** designed for evaluating AI agents under the Project Anvil framework.

Each task focuses on **algorithmic reasoning, data structures, and system design concepts**, ensuring a balanced difficulty level where AI agents achieve a **1–3 / 5 pass rate**.

---

##  Tech Stack

* **Language:** Python 3.12
* **Testing Framework:** pytest
* **Environment:** Docker-based execution

---

##  Project Structure

```
my-dataset/
├── Dockerfile
├── requirements.txt
├── my-repo/
│   ├── __init__.py
│   └── app.py
│
├── task-1/
│   ├── Dockerfile
│   ├── instance_info.txt
│   ├── run_script.sh
│   ├── task_tests.py
│   ├── parser.py
│   ├── problem.md
│   └── tasks.csv
│
├── task-2/
├── task-3/
...
├── task-10/
```

---

##  Task Design Principles

Each task in this dataset follows strict guidelines:

* Minimum **6 test cases per task**
* Tests validate **behavior, not implementation**
* Includes **edge cases and constraints**
* Designed to challenge reasoning capabilities of AI agents

---

##  Running Tests Locally

Activate your environment:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run tests:

```bash
pytest -q
```

---

## Anvil Workflow

### Initialize Dataset

```bash
anvil init-dataset \
--dataset my-dataset \
--repo-path /path/to/repo \
--base-image python:3.12
```

---

### Validate Dataset

```bash
anvil validate-dataset -d my-dataset
```

---

### Convert Dataset

```bash
anvil convert-dataset \
-d my-dataset \
-u <your-username> \
--dockerhub-repo <repo-name>
```

---

### Publish Images

```bash
anvil publish-images \
-d my-dataset \
-u <your-username> \
--repo <repo-name>
```

---

### Run Evaluations

Oracle agent:

```bash
anvil run-evals \
-d my-dataset \
--agent oracle \
-u <your-username> \
--dockerhub-repo <repo-name>
```

AI agent:

```bash
anvil run-evals \
-d my-dataset \
--agent mini-swe-agent \
--model anthropic/claude-sonnet-4 \
-u <your-username> \
--dockerhub-repo <repo-name>
```

---

## Evaluation Criteria

A task is considered successful if:

* ✔ Oracle passes **100%**
* ✔ Agent passes **1–3 out of 5 runs**
* ✔ Quality score ≥ **8**
* ✔ Minimum **6 tests per task**

---

##  Important Rules

* ❌ No external code copying
* ❌ No AI-generated solutions
* ✔ All code must be **original**
* ✔ Tasks must follow **Anvil guidelines strictly**

---

##  Author

Developed as part of **Project Anvil Dataset Creation**

---

##  Notes

This dataset is designed for:

* AI evaluation
* Coding challenge systems
* Benchmarking reasoning capabilities

---
