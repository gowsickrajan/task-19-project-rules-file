def get_valid_int(prompt: str, min_val: int = 1) -> int:
    """Prompt the user until a valid integer >= min_val is entered."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value < min_val:
                print(f"Please enter an integer of at least {min_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_score(prompt: str) -> float:
    """Prompt the user until a valid score between 0 and 100 is entered."""
    while True:
        try:
            score = float(input(prompt).strip())
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric score.")


def calculate_letter_grade(average: float) -> str:
    """Return a letter grade based on the numeric average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def main() -> None:
    print("=== Student Grade Calculator ===")

    while True:
        student_name = input("\nEnter student name: ").strip()
        while not student_name:
            student_name = input("Student name cannot be empty. Enter student name: ").strip()

        num_subjects = get_valid_int("Enter number of subjects: ", min_val=1)
        subjects = []

        for i in range(1, num_subjects + 1):
            subject_name = input(f"Enter name for subject {i} (or press Enter for 'Subject {i}'): ").strip()
            if not subject_name:
                subject_name = f"Subject {i}"
            score = get_valid_score(f"Enter score for {subject_name} (0-100): ")
            subjects.append((subject_name, score))

        total_score = sum(score for _, score in subjects)
        average_score = total_score / num_subjects
        letter_grade = calculate_letter_grade(average_score)
        status = "Pass" if average_score >= 60 else "Fail"

        print("\n--- Grade Report ---")
        print(f"Student : {student_name}")
        for subject_name, score in subjects:
            print(f"  {subject_name}: {score:.2f}")
        print(f"Total   : {total_score:.2f} / {num_subjects * 100:.2f}")
        print(f"Average : {average_score:.2f}%")
        print(f"Grade   : {letter_grade}")
        print(f"Status  : {status}")
        print("--------------------")

        again = input("\nCalculate grades for another student? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
