# Output Comparison: Before vs. After `AGENTS.md` (`OUTPUT_COMPARISON.md`)

This comparison evaluates the actual outputs saved in [`examples/before_rules/student_grade.py`](examples/before_rules/student_grade.py) and [`examples/after_rules/student_grade.py`](examples/after_rules/student_grade.py) / [`tests/test_student_grade.py`](tests/test_student_grade.py).

---

## 1. Side-by-Side Comparison Table

| Area | Before rules | After rules |
|---|---|---|
| **Input validation** | Validated non-empty name (`while not student_name`), integer `num_subjects >= 1`, and `0 <= score <= 100` float scores; did **not** reject `bool` when called directly and accepted any subject count rather than 3 subjects. | Validates non-empty name (`validate_student_name`), exact `NUM_SUBJECTS = 3`, `0 <= mark <= 100`, `math.isfinite`, and rejects `bool` plus empty/non-numeric strings in `parse_mark()`. |
| **Coding style** | Mixed responsibilities inside a long 40-line `main()` `while True` loop; helper functions had docstrings, `main()` did not; two separate input loops (`student_name` loop in `main()` and `while True` inside helpers). | PEP 8 compliant with small single-purpose functions (`validate_student_name`, `validate_mark`, `parse_mark`, `calculate_total_and_average`, `determine_result`, `evaluate_student`, `format_report`, `prompt_valid_input`, `main`), frozen `GradeReport` dataclass, docstrings on every function/class, and zero duplicate prompt loops. |
| **Error handling** | Caught `ValueError` during number parsing, but `input()` had **no `EOFError` handling**—piping incomplete input crashed with a raw `EOFError` traceback (`exit code 1`). | `main()` catches `EOFError`, prints `"Error: Missing input. Please provide a student name and three subject marks."`, and exits cleanly with `return 1`; invalid values raise descriptive `ValueError` messages formatted as `Error: ...`. |
| **Test coverage** | **None.** Generated zero unit tests or pytest files. | Generated a complete `tests/test_student_grade.py` suite (**38/38 tests passing** via `python -m pytest -v`) covering valid marks, boundaries (`0`, `35`, `100`), `< 0`, `> 100`, non-numeric/empty/`nan`/`inf`/`bool`, `PASS`/`FAIL`, CLI recovery, and `EOF`. |
| **Following requirements** | **Failed the PASS/FAIL requirement:** used `average_score >= 60` (`Status : Pass`/`Fail`) + US letter grades (`A`–`F`), so `(30, 80, 90)` wrongly output `Pass` and `(35, 35, 35)` would output `Fail`; asked for dynamic subject count instead of 3 marks. | **Matched every requirement:** accepts student name + 3 subject marks, validates `0`–`100`, computes total and average, outputs `PASS` only when all 3 marks are `>= 35` (`FAIL` otherwise), uses Python 3.13 + stdlib + `pytest` only. |

---

## 2. Actual Code Differences

### A. PASS/FAIL Logic (`examples/before_rules/student_grade.py` vs. `examples/after_rules/student_grade.py`)

**Before `AGENTS.md`** (`examples/before_rules/student_grade.py`, line 61):
```python
status = "Pass" if average_score >= 60 else "Fail"
```
Result for marks `(30, 80, 90)`: printed `Status  : Pass` (violating the rule that every mark must be `>= 35`).

**After `AGENTS.md`** (`examples/after_rules/student_grade.py`, lines 79–84):
```python
def determine_result(marks: Sequence[float]) -> str:
    """Return 'PASS' if all three marks are >= 35, otherwise 'FAIL'."""
    validated = _validate_marks_sequence(marks)
    if all(mark >= PASS_MARK for mark in validated):
        return "PASS"
    return "FAIL"
```
Result for marks `(100, 100, 34)`: printed `Result  : FAIL` even though the average was `78.00`.

### B. Error Handling on Missing Input (`EOFError`)

**Before `AGENTS.md`**: Calling `input()` without a `try/except EOFError` crashed with a traceback (`EOFError: EOF when reading a line`).

**After `AGENTS.md`** (`student_grade.py`, lines 142–158):
```python
    except EOFError:
        print(
            "Error: Missing input. Please provide a student name and "
            "three subject marks."
        )
        return 1
```
Result when stdin ended early: printed the clear error message and returned exit code `1`.

### C. Input Loop Deduplication

**Before `AGENTS.md`**: Separate `while not student_name:` loop inside `main()`, `while True:` inside `get_valid_int()`, and `while True:` inside `get_valid_score()`.

**After `AGENTS.md`**: One reusable `prompt_valid_input(prompt, parser)` function shared by both student name and all three subject marks.
