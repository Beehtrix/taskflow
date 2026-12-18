---
paths:
  - "tests/**/*.py"
---
- One behaviour per test; the test name says which behaviour
- Reuse existing fixtures; do not create new ones
- Assert on the HTTP response, not on internal functions
