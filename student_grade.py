"""Student Grade Calculator CLI application."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
import math
import sys
from typing import TypeVar

NUM_SUBJECTS = 3
MIN_MARK = 0.0
MAX_MARK = 100.0
PASS_MARK = 35.0

T = TypeVar("T")


@dataclass(frozen=True)
class GradeReport:
    """Immutable grade report for a student."""

    name: str
    marks: tuple[float, ...]
    total: float
    average: float
    result: str


def validate_student_name(raw_name: str) -> str:
    """Validate and normalize a non-empty student name."""
    cleaned_name = raw_name.strip()
    if not cleaned_name:
        raise ValueError("Student name cannot be empty.")
    return cleaned_name


def validate_mark(mark: float) -> float:
    """Validate that a mark is a finite number between 0 and 100."""
    if (
        isinstance(mark, bool)
        or not isinstance(mark, (int, float))
        or not math.isfinite(mark)
    ):
        raise ValueError(
            "Invalid mark: please enter a finite numeric value."
        )
    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError("Mark must be between 0 and 100 inclusive.")
    return float(mark)


def parse_mark(raw_mark: str) -> float:
    """Parse raw text input into a validated mark between 0 and 100."""
    cleaned = raw_mark.strip()
    if not cleaned:
        raise ValueError(
            "Mark cannot be empty. Enter a number between 0 and 100."
        )
    try:
        numeric_value = float(cleaned)
    except ValueError as exc:
        raise ValueError(
            "Invalid mark: please enter a numeric value."
        ) from exc
    return validate_mark(numeric_value)


def _validate_marks_sequence(marks: Sequence[float]) -> tuple[float, ...]:
    """Validate that marks contains exactly three valid subject marks."""
    if len(marks) != NUM_SUBJECTS:
        raise ValueError(f"Expected exactly {NUM_SUBJECTS} marks.")
    return tuple(validate_mark(mark) for mark in marks)


def calculate_total_and_average(
    marks: Sequence[float],
) -> tuple[float, float]:
    """Calculate the total and average for three validated marks."""
    validated = _validate_marks_sequence(marks)
    total = sum(validated)
    average = total / len(validated)
    return total, average


def determine_result(marks: Sequence[float]) -> str:
    """Return 'PASS' if all three marks are >= 35, otherwise 'FAIL'."""
    validated = _validate_marks_sequence(marks)
    if all(mark >= PASS_MARK for mark in validated):
        return "PASS"
    return "FAIL"


def evaluate_student(name: str, marks: Sequence[float]) -> GradeReport:
    """Validate inputs and produce a complete GradeReport."""
    validated_name = validate_student_name(name)
    validated_marks = _validate_marks_sequence(marks)
    total, average = calculate_total_and_average(validated_marks)
    result = determine_result(validated_marks)
    return GradeReport(
        name=validated_name,
        marks=validated_marks,
        total=total,
        average=average,
        result=result,
    )


def format_report(report: GradeReport) -> str:
    """Format a GradeReport into a readable multi-line summary."""
    lines = [
        "\n--- Grade Report ---",
        f"Student : {report.name}",
    ]
    for index, mark in enumerate(report.marks, start=1):
        lines.append(f"Subject {index}: {mark:.2f}")
    lines.extend(
        [
            f"Total   : {report.total:.2f}",
            f"Average : {report.average:.2f}",
            f"Result  : {report.result}",
            "--------------------",
        ]
    )
    return "\n".join(lines)


def prompt_valid_input(prompt: str, parser: Callable[[str], T]) -> T:
    """Prompt until valid input is parsed; propagate EOFError if missing."""
    while True:
        raw_value = input(prompt)
        try:
            return parser(raw_value)
        except ValueError as exc:
            print(f"Error: {exc}")


def main() -> int:
    """Run the Student Grade Calculator CLI."""
    print("=== Student Grade Calculator ===")
    try:
        name = prompt_valid_input(
            "Enter student name: ",
            validate_student_name,
        )
        marks = [
            prompt_valid_input(
                f"Enter mark for Subject {index} (0-100): ",
                parse_mark,
            )
            for index in range(1, NUM_SUBJECTS + 1)
        ]
    except EOFError:
        print(
            "Error: Missing input. Please provide a student name and "
            "three subject marks."
        )
        return 1

    report = evaluate_student(name, marks)
    print(format_report(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
