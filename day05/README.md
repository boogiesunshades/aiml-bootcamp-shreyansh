# CodeTrade Day 05 — Software Engineering Habits & Week 1 Deliverable

This directory contains the **Day 05** project for Phase 1, Week 1 of the AI/ML Bootcamp: unit testing with `pytest`, Google-style docstrings, static type checking with `mypy`, formatting and linting with `black` and `ruff`, Git hooks with `pre-commit`, and the reusable `student_utils` module extracted from Day 02.

## Project Structure

```text
aiml_bootcamp-shreyansh/
├── .pre-commit-config.yaml
├── requirements.txt
├── generate_day05.py
└── day05/
    ├── Day05_Software_Engineering_Habits.ipynb
    ├── mathutils.py
    ├── test_mathutils.py
    ├── student_utils.py
    ├── test_student_utils.py
    └── README.md
```

## Setup & Dependencies

Activate your existing virtual environment and install the development dependencies (standard library + tooling only; no data-analysis libraries are required):

```bash
cd ~/Desktop/python-practice/aiml_bootcamp-shreyansh
source .venv/bin/activate
pip install -r requirements.txt
pre-commit install
```

## Module Overview

- **`day05/mathutils.py`**: Pure-Python utility functions (`average`, `biggest`, `is_prime`) with type hints, Google-style docstrings, and explicit edge-case handling.
- **`day05/student_utils.py`**: Reusable `Student` class extracted from Day 02 along with helper functions (`grade_label`, `class_average`, `top_student`).
  - `Student.average()` returns `0.0` when no marks have been added.
  - `Student.highest()` and `Student.lowest()` return `None` when no marks have been added.
  - `Student.add_mark(score)` validates that `0 <= score <= 100` and raises `ValueError` otherwise.

## Usage Example

```python
from day05.student_utils import Student, class_average, grade_label, top_student

aarav = Student(name="Aarav", roll=101)
aarav.add_mark(88)
aarav.add_mark(94)

meera = Student(name="Meera", roll=102)
meera.add_mark(79)
meera.add_mark(85)

print(f"{aarav.name}: avg={aarav.average():.1f}, grade={grade_label(aarav.average())}")
print(f"Highest mark for {aarav.name}: {aarav.highest()}")
print(f"Class average: {class_average([aarav, meera]):.1f}")

leader = top_student([aarav, meera])
if leader is not None:
    print(f"Top student: {leader.name}")
```

## Running Tests & Quality Checks

Run all commands from the `aiml_bootcamp-shreyansh/` project root:

```bash
# 1. Run unit tests with verbose output
pytest -v day05

# 2. Check formatting with Black
black --check day05 generate_day05.py

# 3. Lint with Ruff
ruff check day05 generate_day05.py

# 4. Run static type checking with mypy
mypy day05/mathutils.py day05/student_utils.py day05/test_mathutils.py day05/test_student_utils.py

# 5. Run all pre-commit hooks manually
pre-commit run --all-files
```
