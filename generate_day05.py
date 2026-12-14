"""Generator script for the CodeTrade Day 05 project.

Creates all Day 05 files, builds Day05_Software_Engineering_Habits.ipynb
programmatically using nbformat (with a standard-library JSON fallback if
nbformat is unavailable), and packages CodeTrade_Day05_Complete.zip.

Safe to execute multiple times; never touches Day 01-04 directories.
"""

from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path
from typing import Any

try:
    import nbformat
    from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

    HAS_NBFORMAT = True
except ImportError:  # pragma: no cover - fallback when nbformat is absent
    HAS_NBFORMAT = False


PRE_COMMIT_CONFIG = """repos:
  - repo: https://github.com/psf/black
    rev: 24.10.0
    hooks:
      - id: black
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0
    hooks:
      - id: ruff
"""

REQUIREMENTS_TXT = """pytest
black
ruff
mypy
pre-commit
nbformat
"""

MATHUTILS_PY = '''"""Utility functions for basic arithmetic and prime number checks."""

from typing import Optional


def average(nums: list[int]) -> float:
    """Return the arithmetic mean of a list of integers.

    Args:
        nums: A list of integers to average.

    Returns:
        The arithmetic mean as a float, or 0.0 if the list is empty.
    """
    if not nums:
        return 0.0
    return sum(nums) / len(nums)


def biggest(nums: list[int]) -> Optional[int]:
    """Return the largest integer in a list.

    Args:
        nums: A list of integers to inspect.

    Returns:
        The maximum integer in the list, or None if the list is empty.
    """
    if not nums:
        return None
    largest = nums[0]
    for number in nums[1:]:
        if number > largest:
            largest = number
    return largest


def is_prime(n: int) -> bool:
    """Return whether an integer is a prime number.

    Integers less than or equal to 1 are not prime.

    Args:
        n: The integer to test for primality.

    Returns:
        True if n is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True
'''

TEST_MATHUTILS_PY = '''"""Unit tests for the mathutils module."""

from mathutils import average, biggest, is_prime


def test_average_normal_cases() -> None:
    """Verify average on typical non-empty integer lists."""
    assert average([10, 20, 30]) == 20.0
    assert average([-5, 5]) == 0.0
    assert average([1, 2]) == 1.5


def test_average_edge_cases() -> None:
    """Verify average on empty, single-element, and zero lists."""
    assert average([]) == 0.0
    assert average([42]) == 42.0
    assert average([0, 0, 0]) == 0.0


def test_biggest_normal_cases() -> None:
    """Verify biggest on positive and negative integer lists."""
    assert biggest([3, 17, 9, 4]) == 17
    assert biggest([-10, -3, -50]) == -3


def test_biggest_edge_cases() -> None:
    """Verify biggest on empty, single-element, and zero lists."""
    assert biggest([]) is None
    assert biggest([7]) == 7
    assert biggest([0]) == 0


def test_is_prime_primes() -> None:
    """Verify is_prime returns True for known prime numbers."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(13) is True
    assert is_prime(97) is True


def test_is_prime_non_primes_and_edge_cases() -> None:
    """Verify is_prime returns False for 0, 1, negatives, and composites."""
    assert is_prime(-7) is False
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(9) is False
    assert is_prime(100) is False
'''

STUDENT_UTILS_PY = '''"""Reusable student grade-tracking utilities extracted from Day 02."""

from typing import Optional


class Student:
    """Represent a student and track their assessment marks.

    Attributes:
        name: The student's full name.
        roll: The student's numeric roll identifier.
        marks: A list of numeric marks recorded for this student.
    """

    def __init__(self, name: str, roll: int) -> None:
        """Initialize a Student with a name, roll number, and empty marks list.

        Args:
            name: The student's name.
            roll: The student's roll number.
        """
        self.name = name
        self.roll = roll
        self.marks: list[float] = []

    def add_mark(self, score: float) -> None:
        """Append a validated mark to the student's marks list.

        Args:
            score: A numeric mark between 0 and 100 inclusive.

        Raises:
            ValueError: If score is less than 0 or greater than 100.
        """
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        self.marks.append(float(score))

    def average(self) -> float:
        """Return the student's average mark, or 0.0 if no marks exist.

        Returns:
            The arithmetic mean of recorded marks, or 0.0 when empty.
        """
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def highest(self) -> Optional[float]:
        """Return the student's highest mark, or None if no marks exist.

        Returns:
            The maximum mark recorded, or None when no marks are present.
        """
        if not self.marks:
            return None
        return max(self.marks)

    def lowest(self) -> Optional[float]:
        """Return the student's lowest mark, or None if no marks exist.

        Returns:
            The minimum mark recorded, or None when no marks are present.
        """
        if not self.marks:
            return None
        return min(self.marks)


def grade_label(average_score: float) -> str:
    """Return a letter grade label for a given average score.

    Args:
        average_score: A numeric average score between 0 and 100.

    Returns:
        A single-letter grade ('A', 'B', 'C', 'D', or 'F').
    """
    if average_score >= 90:
        return "A"
    if average_score >= 80:
        return "B"
    if average_score >= 70:
        return "C"
    if average_score >= 60:
        return "D"
    return "F"


def class_average(students: list[Student]) -> float:
    """Return the mean of student averages across a list of students.

    Students with no marks contribute 0.0 via Student.average().

    Args:
        students: A list of Student instances.

    Returns:
        The class-wide average mark, or 0.0 if the student list is empty.
    """
    if not students:
        return 0.0
    total = sum(student.average() for student in students)
    return total / len(students)


def top_student(students: list[Student]) -> Optional[Student]:
    """Return the student with the highest average mark.

    Args:
        students: A list of Student instances.

    Returns:
        The Student with the highest average, or None if the list is empty.
    """
    if not students:
        return None
    return max(students, key=lambda student: student.average())
'''

TEST_STUDENT_UTILS_PY = '''"""Unit tests for the student_utils module."""

import pytest

from student_utils import Student, class_average, grade_label, top_student


def test_student_initialization_and_independent_marks() -> None:
    """Verify each Student starts with an independent empty marks list."""
    first_student = Student(name="Aarav", roll=101)
    second_student = Student(name="Meera", roll=102)

    first_student.add_mark(88)

    assert first_student.name == "Aarav"
    assert first_student.roll == 101
    assert first_student.marks == [88.0]
    assert second_student.marks == []


def test_student_empty_marks_edge_cases() -> None:
    """Verify average, highest, and lowest behavior when no marks exist."""
    student = Student(name="Diya", roll=103)

    assert student.average() == 0.0
    assert student.highest() is None
    assert student.lowest() is None


def test_student_single_and_multiple_marks() -> None:
    """Verify average, highest, and lowest with one and multiple marks."""
    student = Student(name="Kabir", roll=104)
    student.add_mark(75)

    assert student.average() == 75.0
    assert student.highest() == 75.0
    assert student.lowest() == 75.0

    student.add_mark(95)
    student.add_mark(0)

    assert student.average() == pytest.approx(170.0 / 3.0)
    assert student.highest() == 95.0
    assert student.lowest() == 0.0


def test_student_add_mark_boundary_and_invalid_scores() -> None:
    """Verify boundary marks 0 and 100 succeed and out-of-range scores fail."""
    student = Student(name="Rohan", roll=105)
    student.add_mark(0)
    student.add_mark(100)
    assert student.marks == [0.0, 100.0]

    with pytest.raises(ValueError):
        student.add_mark(-1)

    with pytest.raises(ValueError):
        student.add_mark(101)


def test_grade_label_thresholds() -> None:
    """Verify letter grade boundaries from A through F."""
    assert grade_label(95.0) == "A"
    assert grade_label(90.0) == "A"
    assert grade_label(85.0) == "B"
    assert grade_label(72.5) == "C"
    assert grade_label(60.0) == "D"
    assert grade_label(59.9) == "F"


def test_class_average_and_top_student() -> None:
    """Verify class_average and top_student on populated and empty lists."""
    assert class_average([]) == 0.0
    assert top_student([]) is None

    alice = Student(name="Alice", roll=1)
    alice.add_mark(80)
    alice.add_mark(90)

    bob = Student(name="Bob", roll=2)
    bob.add_mark(60)
    bob.add_mark(70)

    cohort = [alice, bob]
    assert class_average(cohort) == 75.0
    assert top_student(cohort) is alice
'''

README_MD = """# CodeTrade Day 05 — Software Engineering Habits & Week 1 Deliverable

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
"""


def build_notebook_cells() -> list[tuple[str, str]]:
    """Return ordered (cell_type, source) pairs for the Day 05 notebook."""
    return [
        (
            "markdown",
            (
                "# Day 05 — Software Engineering Habits & Week 1 Deliverable\n\n"
                "**Phase:** 1 | **Week:** 1 | **Day:** 5 of 120\n\n"
                "This notebook walks through all six Day 05 tasks in order:\n"
                "1. **Task 01** — First real tests (`mathutils.py`, `test_mathutils.py`, `pytest -v`)\n"
                "2. **Task 02** — Docstrings (module + Google-style docstrings, `help(mathutils)`)\n"
                "3. **Task 03** — Type hints + `mypy`\n"
                "4. **Task 04** — `black` + `ruff`\n"
                "5. **Task 05** — `pre-commit` Git hooks\n"
                "6. **Task 06** — Week 1 Deliverable (2% grade): `student_utils.py`, tests, and `README.md`\n\n"
                "> **Note on execution context:** Terminal commands are shown in fenced `bash` blocks "
                "(run them in your VS Code or macOS terminal with `.venv` active). Python code cells "
                "run directly inside this notebook."
            ),
        ),
        (
            "markdown",
            (
                "## Task 01 — First real tests\n\n"
                "### Purpose & Logic\n"
                "Writing automated tests verifies that our functions behave correctly on both normal inputs "
                "and tricky edge cases (empty lists, zero, one, negative numbers) without manual re-checking.\n\n"
                "We created two files:\n"
                "- `day05/mathutils.py` implementing `average(nums)`, `biggest(nums)`, and `is_prime(n)`\n"
                "- `day05/test_mathutils.py` containing `pytest` tests for each function\n\n"
                "### Running `pytest -v` (Terminal)\n"
                "```bash\n"
                "cd ~/Desktop/python-practice/aiml_bootcamp-shreyansh\n"
                "source .venv/bin/activate\n"
                "pytest -v day05/test_mathutils.py\n"
                "```\n\n"
                "**Expected output:**\n"
                "```text\n"
                "day05/test_mathutils.py::test_average_normal_cases PASSED\n"
                "day05/test_mathutils.py::test_average_edge_cases PASSED\n"
                "day05/test_mathutils.py::test_biggest_normal_cases PASSED\n"
                "day05/test_mathutils.py::test_biggest_edge_cases PASSED\n"
                "day05/test_mathutils.py::test_is_prime_primes PASSED\n"
                "day05/test_mathutils.py::test_is_prime_non_primes_and_edge_cases PASSED\n"
                "```"
            ),
        ),
        (
            "code",
            (
                "# Verify mathutils functions directly in Python\n"
                "from mathutils import average, biggest, is_prime\n\n"
                "sample_scores = [10, 20, 30]\n"
                "empty_scores: list[int] = []\n\n"
                'print("Average of sample_scores:", average(sample_scores))\n'
                'print("Average of empty_scores:", average(empty_scores))\n'
                'print("Biggest in sample_scores:", biggest(sample_scores))\n'
                'print("Biggest in empty_scores:", biggest(empty_scores))\n'
                'print("Is 2 prime?:", is_prime(2))\n'
                'print("Is 1 prime?:", is_prime(1))\n'
                'print("Is 0 prime?:", is_prime(0))'
            ),
        ),
        (
            "markdown",
            (
                "### Exercise: Deliberate Test Failure and Fix\n"
                "To see how `pytest` catches regressions, imagine `is_prime` was broken to return `True` for `1`:\n\n"
                "```python\n"
                "def broken_is_prime(n: int) -> bool:\n"
                "    if n <= 0:  # BUG: forgets that 1 is not prime\n"
                "        return False\n"
                "    return True\n"
                "```\n"
                "Running `assert broken_is_prime(1) is False` raises `AssertionError`, and `pytest -v` "
                "highlights the exact failing test and assertion values. Restoring `if n <= 1: return False` "
                "fixes the failure."
            ),
        ),
        (
            "code",
            (
                "# Demonstration of catching a broken implementation and verifying the fixed version\n"
                "def broken_average(nums: list[int]) -> float:\n"
                "    # Deliberate bug: forgets to handle an empty list\n"
                "    return sum(nums) / len(nums)\n\n"
                "try:\n"
                "    broken_average([])\n"
                "except ZeroDivisionError as error:\n"
                '    print("Caught expected failure in broken_average([]):", type(error).__name__)\n\n'
                "# Corrected implementation from mathutils\n"
                "assert average([]) == 0.0\n"
                'print("Fixed average([]) passed:", average([]))'
            ),
        ),
        (
            "markdown",
            (
                "### Look It Up — Task 01\n"
                "- **Why are test files named `test_*.py` and test functions named `test_*`?**\n"
                "  `pytest` uses automatic test discovery conventions: it searches for files matching `test_*.py` "
                "(or `*_test.py`) and collects functions prefixed with `test_` so you never have to register tests manually.\n"
                "- **Is 1 prime? What about 2 and 0?**\n"
                "  `1` is **not** prime (a prime number must have exactly two distinct positive divisors: 1 and itself). "
                "`0` is **not** prime (every non-zero integer divides 0). `2` **is** prime (its only positive divisors are 1 and 2, "
                "making it the smallest and only even prime).\n"
                "- **What additional information does `pytest -v` display?**\n"
                "  Verbose mode (`-v`) prints each individual test's file path, function name, and `PASSED`/`FAILED` status "
                "on its own line instead of compact dots, plus fuller diff details on failures.\n\n"
                "**Task 01 is complete** when `mathutils.py` and `test_mathutils.py` exist, cover normal and edge cases, "
                "and `pytest -v` passes all tests."
            ),
        ),
        (
            "markdown",
            (
                "## Task 02 — Docstrings\n\n"
                "### Purpose & Logic\n"
                "Docstrings attach structured documentation directly to modules, classes, and functions as `__doc__` "
                "attributes so tools like `help()`, VS Code hover tooltips, and documentation generators can read them.\n\n"
                "In `day05/mathutils.py`, every function uses **Google-style docstrings** with:\n"
                '- An imperative one-line summary (e.g., `"Return the arithmetic mean of a list of integers."`)\n'
                "- `Args:` and `Returns:` sections\n"
                "- Explicit documentation of edge-case behavior (`[]` -> `0.0` or `None`, `n <= 1` -> `False`)\n\n"
                "### Exercise: Inspecting with `help(mathutils)`"
            ),
        ),
        (
            "code",
            ("import mathutils\n\n" "help(mathutils)"),
        ),
        (
            "markdown",
            (
                "### Look It Up — Task 02\n"
                "- **What is the difference between a docstring and a `#` comment?**\n"
                "  A `#` comment is ignored by the Python compiler and is meant for readers of the source code. "
                "A docstring is a string literal placed as the first statement of a module, class, or function; Python "
                "stores it in `__doc__` so `help()` and IDEs can display it at runtime.\n"
                '- **Why use imperative wording such as "Return"?**\n'
                '  PEP 257 recommends imperative mood ("Return the average...", not "Returns the average...") because '
                "a docstring reads like a command describing what the function does when called.\n"
                "- **What are Google-style and NumPy-style docstrings?**\n"
                "  Both are widely adopted docstring conventions. **Google-style** uses indented sections like `Args:` "
                "and `Returns:`, which are compact and easy to read. **NumPy-style** uses underlined section headers "
                "(`Parameters` / `----------`), common in scientific libraries with many parameters.\n\n"
                "**Task 02 is complete** when `mathutils.py` has a module docstring and Google-style docstrings on every "
                "function, and `help(mathutils)` displays clean documentation."
            ),
        ),
        (
            "markdown",
            (
                "## Task 03 — Type hints + `mypy`\n\n"
                "### Purpose & Logic\n"
                "Type hints annotate expected argument and return types (such as `list[int]`, `float`, `bool`, and "
                "`Optional[int]`). Static type checkers like `mypy` analyze these annotations *before* running the code "
                "to catch type mismatches early.\n\n"
                "### Running `mypy` (Terminal)\n"
                "```bash\n"
                "mypy day05/mathutils.py\n"
                "```\n"
                "**Expected output:** `Success: no issues found in 1 source file`\n\n"
                "### Controlled Exercise: Detecting a Return-Type Bug\n"
                "If you temporarily change `average()` to return a string:\n"
                "```python\n"
                "def average(nums: list[int]) -> float:\n"
                '    return "not a float"  # Intentional type error\n'
                "```\n"
                "Running `mypy day05/mathutils.py` reports:\n"
                '`error: Incompatible return value type (got "str", expected "float")  [return-value]`\n\n'
                "Restoring `return sum(nums) / len(nums)` resolves the error."
            ),
        ),
        (
            "code",
            (
                "# Inspect runtime type annotations stored on mathutils functions\n"
                "from mathutils import average, biggest, is_prime\n\n"
                "for func in (average, biggest, is_prime):\n"
                '    print(f"{func.__name__} annotations:", func.__annotations__)'
            ),
        ),
        (
            "markdown",
            (
                "### Look It Up — Task 03\n"
                "- **Do type hints prevent incorrect runtime values?**\n"
                "  No. Python remains dynamically typed at runtime; type hints are not enforced when functions are called "
                "unless you use a separate runtime validation library.\n"
                "- **What does `Optional[int]` mean?**\n"
                "  `Optional[int]` is shorthand for `int | None` (or `Union[int, None]`), meaning the value may be either "
                "an `int` or `None`—for example, `biggest([])` returning `None`.\n"
                "- **What is the difference between Ruff and `mypy`?**\n"
                "  `mypy` is a static **type checker** that verifies type compatibility across variables and function calls. "
                "`ruff` is a fast **linter and formatter** that catches style issues, unused imports, and syntax/logic bugs.\n\n"
                "**Task 03 is complete** when every function in `mathutils.py` has complete type hints and `mypy day05/mathutils.py` "
                "reports zero issues."
            ),
        ),
        (
            "markdown",
            (
                "## Task 04 — `black` + `ruff`\n\n"
                "### Purpose & Logic\n"
                "- **Black** automatically formats Python code to a single deterministic style.\n"
                "- **Ruff** inspects code for bugs, unused imports, undefined names, and style violations.\n\n"
                "### Exercise 1: Formatting Messy Code with Black (Terminal)\n"
                "Suppose `mathutils.py` had messy spacing and quotes:\n"
                "```python\n"
                "def average( nums:list[int] )->float:\n"
                "    if not nums:return 0.0\n"
                "    return sum(nums)/len(nums)\n"
                "```\n"
                "Run Black and inspect the diff:\n"
                "```bash\n"
                "black day05/mathutils.py\n"
                "git diff day05/mathutils.py\n"
                "```\n"
                "Black expands the single-line `if`, adds spaces around operators and colons, and normalizes quotes.\n\n"
                "### Exercise 2: Unused Imports & Undefined Variables with Ruff (Terminal)\n"
                "If you temporarily add `import sys` (unused) to `mathutils.py` and run:\n"
                "```bash\n"
                "ruff check day05/mathutils.py\n"
                "```\n"
                "Ruff reports `F401 [*] sys imported but unused`. Running:\n"
                "```bash\n"
                "ruff check --fix day05/mathutils.py\n"
                "```\n"
                "automatically removes the unused import.\n\n"
                "Similarly, if a function references an undefined variable:\n"
                "```python\n"
                "def buggy_example() -> int:\n"
                "    return missing_variable + 1\n"
                "```\n"
                "Ruff reports `F821 Undefined name 'missing_variable'` by parsing the file's Abstract Syntax Tree (AST) "
                "and checking symbol scopes without executing the code.\n\n"
                "### Look It Up — Task 04\n"
                "- **What is the difference between Black and Ruff?**\n"
                "  Black is an opinionated code formatter focused purely on layout (whitespace, line wrapping, quotes). "
                "Ruff is primarily an ultra-fast linter (checking hundreds of bug/style rules) that also includes formatting.\n"
                "- **Why is consistent formatting valuable?**\n"
                "  It eliminates style debates in code reviews, keeps `git diff` clean and focused on logic changes, "
                "and makes every file immediately readable.\n"
                "- **What kinds of bugs can Ruff identify without executing the code?**\n"
                "  Undefined names (`F821`), unused imports/variables (`F401`, `F841`), mutable default arguments (`B006`), "
                "unreachable code, shadowed variables, and comparison mistakes (such as `== None` instead of `is None`).\n\n"
                "**Task 04 is complete** when `black --check day05` and `ruff check day05` both pass cleanly."
            ),
        ),
        (
            "markdown",
            (
                "## Task 05 — `pre-commit`\n\n"
                "### Purpose & Logic\n"
                "`pre-commit` runs automated checks (such as Black and Ruff) every time you run `git commit`, preventing "
                "unformatted or buggy code from entering your Git history.\n\n"
                "The root `.pre-commit-config.yaml` configures both `black` (`24.10.0`) and `ruff` (`v0.8.0`).\n\n"
                "### Installing and Enabling `pre-commit` (Terminal)\n"
                "```bash\n"
                "pip install pre-commit\n"
                "pre-commit install\n"
                "```\n\n"
                "### Exercise: Blocked Commit -> Auto-Fix -> Successful Commit (Terminal)\n"
                "1. Introduce deliberately bad formatting (e.g., `x=1+2` with no spaces) and stage the file:\n"
                "   ```bash\n"
                "   git add day05/mathutils.py\n"
                '   git commit -m "test formatting hook"\n'
                "   ```\n"
                "2. **Expected observation:** The `black` hook **fails** and blocks the commit, reformatting the file on disk.\n"
                "3. Inspect the changes with `git diff`, re-stage the reformatted file, fix any remaining Ruff warnings, "
                "and commit again:\n"
                "   ```bash\n"
                "   git add day05/mathutils.py\n"
                '   git commit -m "feat(day05): add mathutils with passing hooks"\n'
                "   ```\n"
                "4. All hooks report `Passed`, and the commit succeeds.\n\n"
                "### Look It Up — Task 05\n"
                "- **What is a Git hook?**\n"
                "  A script stored in `.git/hooks/` that Git automatically executes before or after specific Git events.\n"
                "- **At what other moments can Git hooks run?**\n"
                "  Common hook stages include `commit-msg` (validating commit message format), `pre-push` (running test suites "
                "before pushing), `post-checkout`, and server-side `pre-receive`.\n"
                "- **Why block a bad commit instead of merely displaying a warning?**\n"
                "  Warnings are easy to ignore under time pressure; blocking ensures broken or unformatted code never enters "
                "the shared repository history.\n"
                "- **Do hooks automatically come along when another developer clones a repository?**\n"
                "  No. `.git/hooks/` is local and not tracked by Git. Collaborators must run `pre-commit install` after cloning "
                "to activate the hooks defined in `.pre-commit-config.yaml`.\n\n"
                "**Task 05 is complete** when `.pre-commit-config.yaml` is at the repository root and `pre-commit install` "
                "is active."
            ),
        ),
        (
            "markdown",
            (
                "## Task 06 — Week 1 Deliverable (2% grade)\n\n"
                "### Purpose & Logic\n"
                "Notebooks are great for exploration, but production projects extract reusable logic into clean, tested, "
                "typed Python modules. Here we extracted the Day 02 `Student` class and grading helpers into "
                "`day05/student_utils.py`, added full tests in `day05/test_student_utils.py`, and documented everything in "
                "`day05/README.md`.\n\n"
                "### Edge-Case Design for `Student`\n"
                "- `average()` returns `0.0` when `self.marks` is empty.\n"
                "- `highest()` and `lowest()` return `None` when `self.marks` is empty (consistent with `mathutils.biggest`).\n"
                "- `add_mark(score)` validates `0 <= score <= 100` and raises `ValueError` for invalid scores.\n"
                "- Each `Student` instance initializes its own `self.marks = []` list so students never share state."
            ),
        ),
        (
            "code",
            (
                "# Import and demonstrate the reusable Student class and helper functions\n"
                "from student_utils import Student, class_average, grade_label, top_student\n\n"
                'aarav = Student(name="Aarav", roll=101)\n'
                "aarav.add_mark(88)\n"
                "aarav.add_mark(94)\n\n"
                'meera = Student(name="Meera", roll=102)\n'
                "meera.add_mark(79)\n"
                "meera.add_mark(85)\n\n"
                "cohort = [aarav, meera]\n"
                "for student in cohort:\n"
                "    student_avg = student.average()\n"
                "    print(\n"
                '        f"{student.name} (Roll {student.roll}): "\n'
                '        f"avg={student_avg:.1f}, grade={grade_label(student_avg)}, "\n'
                '        f"high={student.highest()}, low={student.lowest()}"\n'
                "    )\n\n"
                'print(f"Class average: {class_average(cohort):.1f}")\n'
                "best_student = top_student(cohort)\n"
                "if best_student is not None:\n"
                '    print(f"Top student: {best_student.name}")'
            ),
        ),
        (
            "markdown",
            (
                "### Running Full Verification (Terminal)\n"
                "```bash\n"
                "pytest -v day05\n"
                "black --check day05 generate_day05.py\n"
                "ruff check day05 generate_day05.py\n"
                "mypy day05/mathutils.py day05/student_utils.py day05/test_mathutils.py day05/test_student_utils.py\n"
                "```\n\n"
                "### Look It Up — Task 06\n"
                "- **Which notebook logic is worth keeping in a reusable module?**\n"
                "  Core domain models (`Student`), pure calculations (`average`, `grade_label`), and validation logic that "
                "multiple notebooks or scripts will import—rather than one-off print experiments.\n"
                "- **What edge cases should be considered?**\n"
                "  Empty mark lists (`average` -> `0.0`, `highest`/`lowest` -> `None`), empty student lists (`class_average` -> `0.0`, "
                "`top_student` -> `None`), boundary scores (`0` and `100`), negative or `> 100` scores, and ensuring two "
                "`Student` instances do not accidentally share a mutable default list.\n"
                "- **Could another developer understand and run this project using only the `README.md`?**\n"
                "  Yes. `day05/README.md` documents the directory tree, virtual environment setup, dependency installation, "
                "usage example, and exact commands to run `pytest`, `black`, `ruff`, `mypy`, and `pre-commit`.\n\n"
                "**Task 06 is complete** when `student_utils.py`, `test_student_utils.py`, and `README.md` pass all tests "
                "and quality checks."
            ),
        ),
    ]


def write_notebook(notebook_path: Path) -> None:
    """Create the Day 05 Jupyter notebook using nbformat (or JSON fallback)."""
    cells_spec = build_notebook_cells()
    if HAS_NBFORMAT:
        notebook = new_notebook()
        for cell_type, source in cells_spec:
            if cell_type == "markdown":
                notebook.cells.append(new_markdown_cell(source))
            else:
                notebook.cells.append(new_code_cell(source))
        notebook.metadata["kernelspec"] = {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        }
        notebook.metadata["language_info"] = {
            "name": "python",
            "version": "3.11",
        }
        nbformat.validate(notebook)
        with notebook_path.open("w", encoding="utf-8") as handle:
            nbformat.write(notebook, handle)
    else:
        cells_json: list[dict[str, Any]] = []
        for index, (cell_type, source) in enumerate(cells_spec):
            cell: dict[str, Any] = {
                "cell_type": cell_type,
                "id": f"day05-cell-{index:02d}",
                "metadata": {},
                "source": source.splitlines(keepends=True),
            }
            if cell_type == "code":
                cell["execution_count"] = None
                cell["outputs"] = []
            cells_json.append(cell)

        notebook_dict: dict[str, Any] = {
            "cells": cells_json,
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3",
                },
                "language_info": {
                    "name": "python",
                    "version": "3.11",
                },
            },
            "nbformat": 4,
            "nbformat_minor": 5,
        }
        notebook_path.write_text(
            json.dumps(notebook_dict, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )


def generate_project(project_root: Path, zip_output_path: Path) -> list[Path]:
    """Generate all Day 05 project files and package them into a ZIP archive.

    Args:
        project_root: Root directory (e.g. aiml_bootcamp-shreyansh).
        zip_output_path: Destination path for CodeTrade_Day05_Complete.zip.

    Returns:
        List of generated file paths.
    """
    day05_dir = project_root / "day05"
    day05_dir.mkdir(parents=True, exist_ok=True)

    file_contents = {
        project_root / ".pre-commit-config.yaml": PRE_COMMIT_CONFIG,
        project_root / "requirements.txt": REQUIREMENTS_TXT,
        day05_dir / "mathutils.py": MATHUTILS_PY,
        day05_dir / "test_mathutils.py": TEST_MATHUTILS_PY,
        day05_dir / "student_utils.py": STUDENT_UTILS_PY,
        day05_dir / "test_student_utils.py": TEST_STUDENT_UTILS_PY,
        day05_dir / "README.md": README_MD,
    }

    generated_files: list[Path] = []
    for path, content in file_contents.items():
        path.write_text(content, encoding="utf-8")
        generated_files.append(path)

    notebook_path = day05_dir / "Day05_Software_Engineering_Habits.ipynb"
    write_notebook(notebook_path)
    generated_files.append(notebook_path)

    self_path = Path(__file__).resolve()
    root_generator = project_root / "generate_day05.py"
    if self_path != root_generator.resolve():
        root_generator.write_text(
            self_path.read_text(encoding="utf-8"),
            encoding="utf-8",
        )
    generated_files.append(root_generator)

    zip_output_path.parent.mkdir(parents=True, exist_ok=True)
    archive_prefix = project_root.name
    with zipfile.ZipFile(zip_output_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file_path in generated_files:
            arcname = (
                f"{archive_prefix}/{file_path.relative_to(project_root).as_posix()}"
            )
            archive.write(file_path, arcname=arcname)

    return generated_files


def main() -> None:
    """Parse CLI arguments and run the Day 05 project generator."""
    parser = argparse.ArgumentParser(description="Generate CodeTrade Day 05 project.")
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Target project root directory (default: script directory).",
    )
    parser.add_argument(
        "--zip-path",
        type=Path,
        default=None,
        help="Optional output path for CodeTrade_Day05_Complete.zip.",
    )
    args = parser.parse_args()

    project_root = args.project_root.resolve()
    zip_path = (
        args.zip_path.resolve()
        if args.zip_path is not None
        else project_root / "CodeTrade_Day05_Complete.zip"
    )

    generated = generate_project(project_root=project_root, zip_output_path=zip_path)
    print(f"Generated {len(generated)} project files under {project_root}:")
    for path in generated:
        print(f"  - {path.relative_to(project_root)}")
    print(f"Packaged ZIP archive: {zip_path}")


if __name__ == "__main__":
    main()
