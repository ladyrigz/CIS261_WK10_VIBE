#Zoe Fullerton
#CIS261
#WK10 VIBE Coding - Student Grade Calculator

"""Student Grade Calculator.

Records are kept as dictionaries and persisted in pipe-delimited text format.
"""

DATA_FILE = "student_grades.txt"


class EscapeRequested(Exception):
    """Raised when the user enters ESC to leave the program."""


def read_input(prompt):
    """Read one input value and allow ESC to exit at any prompt."""
    value = input(prompt)
    if value.strip().lower() == "esc":
        raise EscapeRequested
    return value.strip()


def calculate_average(test1, test2, test3):
    """Calculate and return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_letter_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def calculate_statistics(students):
    """Return the highest, lowest, and class averages."""
    if not students:
        return None

    averages = [student["average"] for student in students]
    return {
        "highest": max(averages),
        "lowest": min(averages),
        "class_average": sum(averages) / len(averages),
    }


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("\nNo student records available.")
        return

    print(
        "\n{:<20} {:<12} {:>8} {:>8} {:>8} {:>9} {:>6}".format(
            "NAME", "STUDENT ID", "TEST 1", "TEST 2", "TEST 3", "AVERAGE", "GRADE"
        )
    )
    print("-" * 78)

    for student in students:
        print(
            "{:<20} {:<12} {:>8.2f} {:>8.2f} {:>8.2f} {:>9.2f} {:>6}".format(
                student["name"],
                student["id"],
                student["test1"],
                student["test2"],
                student["test3"],
                student["average"],
                student["grade"],
            )
        )


def search_student(students):
    """Prompt for a name and display matching students."""
    name = read_input("\nEnter student name to search: ")
    matches = [
        student
        for student in students
        if name.lower() in student["name"].lower()
    ]

    if matches:
        print("\nSearch results:")
        display_students(matches)
    else:
        print("\nNo student found with that name.")


def read_test_score(test_number):
    """Prompt until the user enters a valid test score from 0 to 100."""
    while True:
        raw_score = read_input("Enter Test {} score: ".format(test_number))
        try:
            score = float(raw_score)
        except ValueError:
            print("Invalid score. Please enter a number from 0 to 100.")
            continue

        if 0 <= score <= 100:
            return score
        print("Invalid score. Please enter a number from 0 to 100.")


def add_student(students):
    """Prompt for student details and add a calculated record."""
    name = read_input("\nEnter student name: ")
    if not name:
        print("Student name cannot be empty.")
        return

    student_id = read_input("Enter student ID: ")
    if not student_id:
        print("Student ID cannot be empty.")
        return

    test1 = read_test_score(1)
    test2 = read_test_score(2)
    test3 = read_test_score(3)
    average = calculate_average(test1, test2, test3)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_letter_grade(average),
    }
    students.append(student)
    print("\nStudent record added successfully.")


def save_students(students, filename=DATA_FILE):
    """Save all student records in pipe-delimited format."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                record = "|".join(
                    [
                        student["name"],
                        student["id"],
                        "{:.2f}".format(student["test1"]),
                        "{:.2f}".format(student["test2"]),
                        "{:.2f}".format(student["test3"]),
                        "{:.2f}".format(student["average"]),
                        student["grade"],
                    ]
                )
                file.write(record + "\n")
        print("\nStudent records saved to {}.".format(filename))
        return True
    except OSError as error:
        print("\nError saving student records: {}".format(error))
        return False


def load_students(filename=DATA_FILE):
    """Load student records from pipe-delimited format."""
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                fields = line.split("|")
                if len(fields) != 7:
                    print(
                        "Skipping invalid record on line {}: expected 7 fields.".format(
                            line_number
                        )
                    )
                    continue

                name, student_id, test1, test2, test3, average, grade = fields
                try:
                    test1 = float(test1)
                    test2 = float(test2)
                    test3 = float(test3)
                    average = float(average)
                except ValueError:
                    print(
                        "Skipping invalid record on line {}: scores must be numbers.".format(
                            line_number
                        )
                    )
                    continue

                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": grade,
                    }
                )
        if students:
            print("Loaded {} student record(s).".format(len(students)))
    except FileNotFoundError:
        print("No saved student records found. Starting with an empty list.")
    except OSError as error:
        print("Error loading student records: {}".format(error))

    return students


def display_statistics(students):
    """Calculate and display class statistics."""
    statistics = calculate_statistics(students)
    if statistics is None:
        print("\nNo student records available for statistics.")
        return

    print("\nClass Statistics")
    print("----------------")
    print("Highest average: {:.2f}".format(statistics["highest"]))
    print("Lowest average: {:.2f}".format(statistics["lowest"]))
    print("Class average: {:.2f}".format(statistics["class_average"]))


def main():
    """Run the Student Grade Calculator menu."""
    students = load_students()

    print("=" * 50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("Enter ESC at any prompt, or choose option 5, to save and exit.")
    print("=" * 50)

    while True:
        print("\n" + "=" * 50)
        print(
            "1. Add a student"
            "\n2. Display all students"
            "\n3. Search for a student"
            "\n4. Display class statistics"
            "\n5. Save and exit (or enter ESC)"
        )
        print("=" * 50)

        try:
            choice = read_input("Choose an option (1-5, or ESC to save and exit): ")

            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                display_statistics(students)
            elif choice == "5":
                save_students(students)
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-5.")
        except EscapeRequested:
            save_students(students)
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
