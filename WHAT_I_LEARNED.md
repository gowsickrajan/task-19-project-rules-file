# What I Learned (`WHAT_I_LEARNED.md`)

1. **Without project rules, AI guesses missing specifications:**
   In the `before_rules` run, the AI agent invented US-style `average >= 60` pass logic, A–F letter grades, and a variable subject-count prompt. Those assumptions looked polished at first glance, yet failed the actual internship specification (`PASS` only when all three marks are `>= 35`).

2. **`AGENTS.md` shapes architecture and testability, not just style:**
   Asking for small focused functions, zero duplicate code, and `pytest` testing rules led the after-rules agent to separate `validate_*`, `parse_mark`, `calculate_total_and_average`, `determine_result`, and `format_report` cleanly—making all 38 automated tests straightforward to write and verify.

3. **Safety and "never do" rules prevent silent shortcuts:**
   Explicitly forbidding ignored validation, unnecessary dependencies, and unverified test claims pushed the second implementation to handle `EOFError`, `bool`, `math.isfinite`, and edge boundaries thoroughly using only Python's standard library + `pytest`.

4. **`AGENTS.md` still requires running real verification afterward:**
   Even after `AGENTS.md` produced clean code and tests, actually running `python -m pytest -v` uncovered a real configuration issue: pytest's default test discovery collided on `test_student_grade.py` existing in both `examples/after_rules/` and `tests/`. Adding [`pytest.ini`](pytest.ini) fixed it immediately—proving why *"Run all tests after changing code"* is essential.
