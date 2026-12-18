# TaskFlow

## Commands
- Run all tests: pytest -q
- Run one file: pytest tests/test_filters.py -q

## Conventions
- Routes live in app/main.py; request and response models in app/schemas.py
- List-shaping logic goes in app/filters.py, not in route functions
- Every new endpoint needs a test in tests/ named test_<module>.py
- Add type hints to every new function

## Traps
- app/legacy_utils.py is old: never import it in new code
- Do not edit web/ unless the task says so

## Git
- Commit messages start with feat:, fix:, docs: or chore:
