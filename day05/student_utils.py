"""Reusable student grade-tracking utilities extracted from Day 02."""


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

    def highest(self) -> float | None:
        """Return the student's highest mark, or None if no marks exist.

        Returns:
            The maximum mark recorded, or None when no marks are present.
        """
        if not self.marks:
            return None
        return max(self.marks)

    def lowest(self) -> float | None:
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


def top_student(students: list[Student]) -> Student | None:
    """Return the student with the highest average mark.

    Args:
        students: A list of Student instances.

    Returns:
        The Student with the highest average, or None if the list is empty.
    """
    if not students:
        return None
    return max(students, key=lambda student: student.average())
