# Demo API Automation – Python, Pytest & Requests

This repository is a **backend API automation demo** built with **Python**, **pytest** and **requests**, using the public **ReqRes API** as a test target.

The goal of this project is to demonstrate **real-world API testing practices**: reusable clients, authentication testing, contract validation and professional reporting with **Allure**.

---

## 🧪 What is covered

- ✅ API smoke tests
- ✅ Authentication testing (login success & error cases)
- ✅ Contract / schema validation (response structure & data types)
- ✅ Reusable API client (session, headers, auth)
- ✅ Pytest fixtures and clean project structure
- ✅ **Allure reports** (visual, dashboard-style)

---

## 🛠 Tech stack

- Python
- pytest
- requests
- python-dotenv
- allure-pytest
- ReqRes public API (https://reqres.in)

---

## 📂 Project structure

```bash
demo-api-automation/
├── src/
│ ├── init.py
│ └── reqres_client.py
│
├── tests/
│ ├── conftest.py
│ ├── test_health.py
│ ├── test_auth.py
│ └── test_contract_users.py
│
├── pytest.ini
├── requirements.txt
└── README.md
```


---

## ⚙️ Setup

### 1️⃣ Create and activate virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

---

## 2️⃣ Install dependencies

```powershell
pip install -r requirements.txt
```

---

## 🔐 Environment variables

```bash
REQRES_BASE_URL=https://reqres.in
REQRES_API_KEY=your_api_key_here
```

ReqRes may require an API key for stable access.
Keys can be created for free at https://reqres.in

---

## ▶️ Run tests

```powershell
pytest -v
```

---

## 📊 Allure report (recommended)

Generate results
```powershell
pytest -v --alluredir=allure-results
```

Generate HTML report
```powershell
allure generate allure-results -o allure-report --clean
```

Open report
```powershell
allure open allure-report
```

The report includes:
- test execution overview
- suites and test cases
- execution times
- pass/fail statistics

---
## 🎯 Why this project

This demo reflects how backend API automation is implemented in real projects:
- Fast feedback compared to UI tests
- Stable and maintainable test structure
- Clear validation of business contracts
- Professional reporting for teams and stakeholders

It can be easily extended with:
- CI/CD integration (GitHub Actions)
- retries and rate-limit handling
- performance testing (k6 / Locust)

---

## 👩‍💻 Author
**María Laura Galbarini**
📅 February 9, 2026