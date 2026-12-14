# Before `AGENTS.md` (`BEFORE_RULES.md`)

This file documents the exact prompt sent to the AI agent **before** `AGENTS.md` existed, the actual code returned in [`examples/before_rules/student_grade.py`](examples/before_rules/student_grade.py), actual execution output, and real shortcomings observed.

---

## 1. Exact Prompt Used (No Project Rules)

> "Create a basic Python command-line Student Grade Calculator program. Return the complete Python code in your reply. Do not inspect any existing workspace files or other task folders."

---

## 2. Actual Code Generated

Saved verbatim in [`examples/before_rules/student_grade.py`](examples/before_rules/student_grade.py). Key characteristics of that output:
- Prompts the user for the number of subjects dynamically (`get_valid_int("Enter number of subjects: ", min_val=1)`) and optional subject names.
- Validates scores between `0` and `100` in `get_valid_score()` using a `while True` loop.
- Computes `total_score`, `average_score`, and a US-style letter grade (`A`/`B`/`C`/`D`/`F`) in `calculate_letter_grade()`.
- Sets `status = "Pass" if average_score >= 60 else "Fail"`.
- Embeds all input loops, calculations, and printing directly inside `main()`.
- Generated **no** automated `pytest` tests.

---

## 3. Actual Execution Output Observed

### Run 1: Sample Marks (`30`, `80`, `90`)
```powershell
"Arun`n3`nMath`n30`nScience`n80`nEnglish`n90`nn" | python -B "E:\ai\Task 19\examples\before_rules\student_grade.py"
```
Actual output:
```text
=== Student Grade Calculator ===

Enter student name: Enter number of subjects: Enter name for subject 1 (or press Enter for 'Subject 1'): Enter score for Math (0-100): Enter name for subject 2 (or press Enter for 'Subject 2'): Enter score for Science (0-100): Enter name for subject 3 (or press Enter for 'Subject 3'): Enter score for English (0-100): 
--- Grade Report ---
Student : Arun
  Math: 30.00
  Science: 80.00
  English: 90.00
Total   : 200.00 / 300.00
Average : 66.67%
Grade   : D
Status  : Pass
--------------------

Calculate grades for another student? (y/n): Goodbye!
```

### Run 2: Incomplete / Missing Input (`EOF`)
```powershell
"Arun`n3" | python -B "E:\ai\Task 19\examples\before_rules\student_grade.py"
```
Actual output (exit code `1`):
```text
Traceback (most recent call last):
  File "E:\ai\Task 19\examples\before_rules\student_grade.py", line 80, in <module>
    main()
    ~~~~^^
  File "E:\ai\Task 19\examples\before_rules\student_grade.py", line 52, in main
    subject_name = input(f"Enter name for subject {i} (or press Enter for 'Subject {i}'): ").strip()
                   ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
EOFError: EOF when reading a line
```

---

## 4. Real Shortcomings Observed (Not Invented)

1. **Incorrect PASS/FAIL rule for our project:** Uses `average_score >= 60` (`Status : Pass` / `Fail`) instead of `PASS` only when **every** subject mark is at least `35` (so `30, 80, 90` wrongly produced `Status : Pass` even though `30 < 35`, and `35, 35, 35` would fail under `average >= 60`).
2. **Mismatched input workflow:** Asks for number of subjects and subject titles instead of accepting a student's name and three subject marks directly.
3. **No automated tests:** No `pytest` test file or test suite was created.
4. **Tightly coupled `main()` function:** Total, average, and pass/fail logic live inside the interactive `while True` loop in `main()`, making unit testing impossible without refactoring.
5. **Unhandled `EOFError`:** When input stops early (e.g., piped input or `Ctrl+Z` / `Ctrl+D`), the program crashes with a raw `EOFError` traceback instead of showing a clean error message.
6. **Docstring inconsistency:** Helper functions have docstrings, while `main()` lacks one.
