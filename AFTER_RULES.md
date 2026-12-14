# After `AGENTS.md` (`AFTER_RULES.md`)

This file documents the exact prompt given **after** [`AGENTS.md`](AGENTS.md) was created, the generated code saved in [`examples/after_rules/student_grade.py`](examples/after_rules/student_grade.py) and [`examples/after_rules/test_student_grade.py`](examples/after_rules/test_student_grade.py), actual execution outputs, and what changed specifically because of `AGENTS.md`.

---

## 1. Exact Prompt Used (With `AGENTS.md` in Workspace)

> "Read E:\ai\Task 19\AGENTS.md first (do not read other task folders). Follow every requirement and rule in E:\ai\Task 19\AGENTS.md strictly to implement the Student Grade Calculator. Return the complete contents of two files in your reply: (1) student_grade.py and (2) tests/test_student_grade.py. Remember: never read other tasks, never hardcode secrets, follow PEP 8, keep functions small and focused with docstrings, reject invalid inputs clearly (including empty names, non-numeric input, marks < 0 or > 100, and EOF/missing input), and display PASS only when all three marks are >= 35 (otherwise FAIL)."

---

## 2. Actual Output Generated & Files Saved

The AI agent returned two clean, modular Python files:
- [`examples/after_rules/student_grade.py`](examples/after_rules/student_grade.py) (also used as root [`student_grade.py`](student_grade.py))
- [`examples/after_rules/test_student_grade.py`](examples/after_rules/test_student_grade.py) (also used as [`tests/test_student_grade.py`](tests/test_student_grade.py))

*(Note: When `python -m pytest -v` ran for the first time, pytest collided on importing `test_student_grade` from both `examples/after_rules/` and `tests/`. Adding [`pytest.ini`](pytest.ini) with `testpaths = tests` and `pythonpath = .` resolved collection cleanly without modifying the saved example snapshot.)*

---

## 3. Actual Execution Outputs Observed

### CLI Test 1 – Valid PASS (`Arun`: `80`, `75`, `90`)
```text
=== Student Grade Calculator ===
Enter student name: Enter mark for Subject 1 (0-100): Enter mark for Subject 2 (0-100): Enter mark for Subject 3 (0-100): 
--- Grade Report ---
Student : Arun
Subject 1: 80.00
Subject 2: 75.00
Subject 3: 90.00
Total   : 245.00
Average : 81.67
Result  : PASS
--------------------
```

### CLI Test 2 – High Average but One Mark Below 35 -> FAIL (`Maya`: `100`, `100`, `34`)
```text
--- Grade Report ---
Student : Maya
Subject 1: 100.00
Subject 2: 100.00
Subject 3: 34.00
Total   : 234.00
Average : 78.00
Result  : FAIL
--------------------
```

### CLI Test 3 – Invalid Inputs (`-5`, `105`, `abc`) Followed by Valid Boundary (`35`, `35`, `35`)
```text
Enter mark for Subject 1 (0-100): Error: Mark must be between 0 and 100 inclusive.
Enter mark for Subject 1 (0-100): Error: Mark must be between 0 and 100 inclusive.
Enter mark for Subject 1 (0-100): Error: Invalid mark: please enter a numeric value.
...
Total   : 105.00
Average : 35.00
Result  : PASS
```

### CLI Test 4 – Missing Input / EOF (`Jordan`, `80`, `90`)
Exited cleanly with exit code `1`:
```text
Error: Missing input. Please provide a student name and three subject marks.
```

### Pytest Suite (`python -m pytest -v`)
- **Result:** `38 passed, 1 warning in 0.12s` (`PytestRemovedIn10Warning` from global `anyio` plugin).

---

## 4. Which Improvements Actually Came from `AGENTS.md`

1. **Exact business rule (`>= 35` per subject & 3 subjects):** Unlike the before-rules version (`average >= 60` and dynamic subject count), the after-rules code enforces `NUM_SUBJECTS = 3` and `all(mark >= 35.0 for mark in validated)`.
2. **Testable architecture (`Coding style` rule):** Validation (`validate_student_name`, `validate_mark`, `parse_mark`), calculation (`calculate_total_and_average`, `determine_result`), formatting (`format_report`), and prompting (`prompt_valid_input`) were cleanly separated instead of buried inside `main()`.
3. **Zero duplicate input loop:** Instead of writing separate `while True` loops for name and marks, a single `prompt_valid_input(prompt, parser)` helper handles both cleanly.
4. **Full `pytest` coverage (`Testing rules`):** Generated `tests/test_student_grade.py` with `38` parametrized tests covering valid marks, `< 0`, `> 100`, non-numeric text, `bool`/`nan`/`inf`, `PASS`/`FAIL`, CLI recovery, and `EOFError`.
5. **What did NOT change solely because of `AGENTS.md`:** Both versions already included `0`–`100` numeric bounds checking, basic whitespace trimming, and helper docstrings—so we do not claim `AGENTS.md` created those from scratch, though `AGENTS.md` extended docstrings to every function (`main()` and dataclasses too) and hardened `bool`/`math.isfinite`/`EOFError` handling.
