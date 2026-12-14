"""Unit and CLI tests for the Student Grade Calculator."""

import io
import pytest

from student_grade import (
    calculate_total_and_average,
    determine_result,
    evaluate_student,
    format_report,
    main,
    parse_mark,
    validate_mark,
    validate_student_name,
)


@pytest.mark.parametrize(
    ("raw_name", "expected"),
    [
        ("Alice", "Alice"),
        ("  Bob Smith  ", "Bob Smith"),
    ],
)
def test_validate_student_name_valid(raw_name: str, expected: str) -> None:
    """Valid names should be stripped and returned."""
    assert validate_student_name(raw_name) == expected


@pytest.mark.parametrize("raw_name", ["", "   ", "\t\n"])
def test_validate_student_name_empty_rejected(raw_name: str) -> None:
    """Empty or whitespace-only student names should raise ValueError."""
    with pytest.raises(ValueError, match="Student name cannot be empty"):
        validate_student_name(raw_name)


@pytest.mark.parametrize(
    ("raw_mark", "expected"),
    [
        ("0", 0.0),
        ("35", 35.0),
        ("100", 100.0),
        (" 72.5 ", 72.5),
    ],
)
def test_parse_mark_valid(raw_mark: str, expected: float) -> None:
    """Valid numeric strings between 0 and 100 should parse as floats."""
    assert parse_mark(raw_mark) == expected


@pytest.mark.parametrize(
    "raw_mark",
    ["", "   ", "abc", "12a", "nan", "inf", "-inf"],
)
def test_parse_mark_non_numeric_or_empty_rejected(raw_mark: str) -> None:
    """Empty, non-numeric, or non-finite mark inputs should raise ValueError."""
    with pytest.raises(ValueError):
        parse_mark(raw_mark)


@pytest.mark.parametrize("bad_mark", [-1, -0.01, -100, 100.01, 101, 250])
def test_validate_mark_out_of_range_rejected(bad_mark: float) -> None:
    """Marks below 0 or above 100 should raise ValueError."""
    with pytest.raises(ValueError, match="between 0 and 100"):
        validate_mark(bad_mark)


def test_validate_mark_boolean_rejected() -> None:
    """Boolean values should not be accepted as numeric marks."""
    with pytest.raises(ValueError, match="finite numeric value"):
        validate_mark(True)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("marks", "expected_total", "expected_avg", "expected_result"),
    [
        ([35, 35, 35], 105.0, 35.0, "PASS"),
        ([100, 100, 100], 300.0, 100.0, "PASS"),
        ([70, 80, 90], 240.0, 80.0, "PASS"),
        ([35.0, 60.5, 84.5], 180.0, 60.0, "PASS"),
    ],
)
def test_pass_cases_and_calculations(
    marks: list[float],
    expected_total: float,
    expected_avg: float,
    expected_result: str,
) -> None:
    """PASS should be returned when all three marks are at least 35."""
    total, average = calculate_total_and_average(marks)
    assert total == pytest.approx(expected_total)
    assert average == pytest.approx(expected_avg)
    assert determine_result(marks) == expected_result


@pytest.mark.parametrize(
    ("marks", "expected_total", "expected_avg"),
    [
        ([0, 0, 0], 0.0, 0.0),
        ([100, 100, 34], 234.0, 78.0),
        ([95, 90, 34.9], 219.9, 73.3),
        ([34, 34, 34], 102.0, 34.0),
    ],
)
def test_fail_cases_including_high_average_and_zeros(
    marks: list[float],
    expected_total: float,
    expected_avg: float,
) -> None:
    """FAIL should be returned whenever any mark is below 35."""
    total, average = calculate_total_and_average(marks)
    assert total == pytest.approx(expected_total)
    assert average == pytest.approx(expected_avg)
    assert determine_result(marks) == "FAIL"


def test_wrong_number_of_marks_rejected() -> None:
    """Passing fewer or more than three marks should raise ValueError."""
    with pytest.raises(ValueError, match="Expected exactly 3 marks"):
        calculate_total_and_average([50, 60])
    with pytest.raises(ValueError, match="Expected exactly 3 marks"):
        determine_result([50, 60, 70, 80])


def test_evaluate_student_and_format_report() -> None:
    """evaluate_student and format_report should produce expected summary."""
    report = evaluate_student("  Priya  ", [80, 90, 100])
    formatted = format_report(report)
    assert report.name == "Priya"
    assert report.total == pytest.approx(270.0)
    assert report.average == pytest.approx(90.0)
    assert report.result == "PASS"
    assert "Student : Priya" in formatted
    assert "Total   : 270.00" in formatted
    assert "Average : 90.00" in formatted
    assert "Result  : PASS" in formatted


def test_cli_valid_pass_and_recovery_from_invalid_inputs(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """CLI should reject invalid inputs clearly and recover on valid input."""
    simulated_input = "\n".join(
        [
            "   ",
            "Liam",
            "-5",
            "105",
            "not-a-number",
            "35",
            "35",
            "35",
        ]
    )
    monkeypatch.setattr("sys.stdin", io.StringIO(simulated_input + "\n"))

    exit_code = main()
    output = capsys.readouterr().out

    assert exit_code == 0
    assert "Error: Student name cannot be empty." in output
    assert "Error: Mark must be between 0 and 100 inclusive." in output
    assert "Error: Invalid mark: please enter a numeric value." in output
    assert "Student : Liam" in output
    assert "Total   : 105.00" in output
    assert "Average : 35.00" in output
    assert "Result  : PASS" in output


def test_cli_fail_when_one_mark_below_35(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """CLI should display FAIL when average is high but one mark < 35."""
    simulated_input = "Maya\n100\n100\n34\n"
    monkeypatch.setattr("sys.stdin", io.StringIO(simulated_input))

    exit_code = main()
    output = capsys.readouterr().out

    assert exit_code == 0
    assert "Total   : 234.00" in output
    assert "Average : 78.00" in output
    assert "Result  : FAIL" in output


@pytest.mark.parametrize(
    "simulated_input",
    [
        "",
        "Jordan\n",
        "Jordan\n80\n90\n",
    ],
)
def test_cli_missing_or_eof_input(
    simulated_input: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """CLI should fail gracefully with a clear error message on EOF input."""
    monkeypatch.setattr("sys.stdin", io.StringIO(simulated_input))

    exit_code = main()
    output = capsys.readouterr().out

    assert exit_code == 1
    assert "Error: Missing input." in output
