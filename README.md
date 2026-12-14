Created an AGENTS.md file defining the project stack, commands, coding style, and safety rules, then compared AI-generated code before and after applying those instructions.

# Task 19 – Complete Project Instructions File

## 1. Project Overview

This project demonstrates how adding a root [`AGENTS.md`](AGENTS.md) instructions file changes an AI coding agent's output when building a **Python Student Grade Calculator**:

- **Before `AGENTS.md`** ([`BEFORE_RULES.md`](BEFORE_RULES.md) & [`examples/before_rules/student_grade.py`](examples/before_rules/student_grade.py)): AI guessed `average >= 60` (`Pass`/`Fail`), asked for a variable number of subjects, lacked `EOFError` handling, tightly coupled logic in `main()`, and created no `pytest` tests.
- **After `AGENTS.md`** ([`AFTER_RULES.md`](AFTER_RULES.md) & [`examples/after_rules/`](examples/after_rules/student_grade.py)): AI implemented the exact 3-subject `>= 35` per-subject `PASS`/`FAIL` rule, separated small documented functions, handled invalid/missing inputs cleanly, and produced a `pytest` suite (`38 passed`).

---

## 2. Project Structure

```text
Task 19/
├── AGENTS.md
├── README.md
├── student_grade.py
├── requirements.txt
├── pytest.ini
├── BEFORE_RULES.md
├── AFTER_RULES.md
├── OUTPUT_COMPARISON.md
├── WHAT_I_LEARNED.md
├── examples/
│   ├── before_rules/
│   │   └── student_grade.py
│   └── after_rules/
│       ├── student_grade.py
│       └── test_student_grade.py
├── tests/
│   └── test_student_grade.py
└── .gitignore
```

---

## 3. Installation & How to Run (Windows)

Check your Python version (`Python 3.13.1` verified):

```powershell
cd "E:\ai\Task 19"
python --version
```

*(Optional)* Create a virtual environment and install `pytest` from [`requirements.txt`](requirements.txt):

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run the Student Grade Calculator application:

```powershell
python student_grade.py
```

Run all automated tests with `pytest`:

```powershell
python -m pytest -v
```

---

## 4. What `AGENTS.md` Contains

[`AGENTS.md`](AGENTS.md) defines five core sections for AI coding agents working in this project:

1. **Project stack:** Python 3.13, standard library, `pytest` for testing, no unnecessary dependencies.
2. **Project commands:** Exact commands to run `student_grade.py`, run `python -m pytest -v`, and check `python --version`.
3. **Coding style:** PEP 8, meaningful names, small focused functions, docstrings on important functions, clear error messages, no duplicate code.
4. **Testing rules:** Test valid marks, marks `< 0` and `> 100`, non-numeric input, `PASS`/`FAIL` conditions, and rerun all tests after edits.
5. **Things the AI agent must never do:** Never hardcode secrets, skip validation, claim unverified tests, delete files/tests without permission, add unneeded packages, alter requirements unasked, fabricate outputs/screenshots, or overwrite user work.

---

## 5. Before-and-After Comparison & Actual Test Results

- **Pytest verification (`python -m pytest -v`):** **`38 passed`**, `0` failed (`1` `PytestRemovedIn10Warning` from global `anyio` plugin, `0.12s`).
- **CLI verification (`student_grade.py`):** Verified `PASS` (`80, 75, 90` -> Total `245.00`, Avg `81.67`, `PASS`), `FAIL` with high average (`100, 100, 34` -> Total `234.00`, Avg `78.00`, `FAIL`), rejection & recovery from negative (`-5`), above-100 (`105`), and invalid text (`abc`), plus clean `EOF` exit (`exit code 1`).
- See [`OUTPUT_COMPARISON.md`](OUTPUT_COMPARISON.md) for the full 5-area comparison table and code diffs.

---

## 6. What I Learned

See [`WHAT_I_LEARNED.md`](WHAT_I_LEARNED.md) for details on how `AGENTS.md` eliminates guesswork, enforces testability and error handling, and still requires human verification through real execution.

---

## 7. Screenshots (Capture Instructions)

No screenshots have been created or included yet. To capture genuine evidence of your completed work:

1. Open Windows Terminal or VS Code Terminal inside `E:\ai\Task 19`.
2. Run `python -m pytest -v` and capture a screenshot showing all `38 passed` tests.
3. Run `python student_grade.py` with both a `PASS` sample (`80, 75, 90`), a `FAIL` sample (`100, 100, 34`), and invalid inputs (`-5`, `105`, `abc`) to capture real CLI execution proof.
4. Optionally store your genuine captures in a `screenshots/` folder and link them here—never use fabricated screenshots.
