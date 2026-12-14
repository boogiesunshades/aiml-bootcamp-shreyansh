"""Unit tests for the student_utils module."""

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
