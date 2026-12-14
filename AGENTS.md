# Project Instructions (`AGENTS.md`)

Follow these rules whenever implementing, modifying, or testing code in `E:\ai\Task 19`.

## Project Overview & Functional Requirements

Build a small Python command-line application called **Student Grade Calculator** in `student_grade.py`:
- Accept a student's name and three subject marks.
- Validate marks between `0` and `100` inclusive.
- Calculate `total` and `average`.
- Display `PASS` only when all three marks are at least `35`; otherwise display `FAIL`.
- Reject invalid input (empty student name, non-numeric text, negative marks, marks above `100`, or missing/EOF input) with a clear error message.

## Project stack

- Python 3.13
- Standard Python library
- `pytest` for testing
- No unnecessary external dependencies

## Project commands

- Run application: `python student_grade.py`
- Run tests: `python -m pytest -v`
- Check Python version: `python --version`

## Coding style

- Follow PEP 8.
- Use meaningful variable and function names.
- Keep functions small and focused (separate validation and grade calculation from CLI I/O so logic can be unit tested).
- Add docstrings to important functions.
- Use clear error messages.
- Avoid duplicate code.

## Testing rules

- Place automated tests in `tests/test_student_grade.py` using `pytest`.
- Test valid marks (`PASS` cases including boundary `35`, `35`, `35` and `100`, `100`, `100`).
- Test marks below `0` and above `100`.
- Test non-numeric input and empty/missing input.
- Test `PASS` and `FAIL` conditions (including one mark below `35` when average is high, and `0`, `0`, `0`).
- Run all tests (`python -m pytest -v`) after changing code.

## Things the AI agent must never do

- Never hardcode passwords, API keys, or tokens.
- Never ignore input validation.
- Never claim tests passed without running them.
- Never delete existing files or tests without permission.
- Never add unnecessary dependencies.
- Never change project requirements without asking.
- Never fabricate test results or screenshots.
- Never overwrite user work without permission.
