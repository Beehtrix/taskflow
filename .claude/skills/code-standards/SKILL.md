---
name: code-standards
description: Applies the TaskFlow code standards when writing or reviewing Python code. Use when adding or changing code in app or tests, or when asked to review code against our standards.
---

Apply these TaskFlow standards. When reviewing, report each rule as PASS or FAIL with the file and line.

1. Every new function has type hints on its parameters and its return value.
2. Every new public function has a one line docstring.
3. List shaping logic lives in app/filters.py as pure functions. Routes in app/main.py stay thin.
4. Never import app/legacy_utils.py in new code.
5. Lines are at most 100 characters. Run ruff check . before you finish.
6. Every new function gets a test in tests/test_<module>.py.
