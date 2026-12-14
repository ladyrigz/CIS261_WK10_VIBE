# Repository Instructions

## Project

- This is a small, beginner-level Python repository for CIS261.
- The main program is `test.py`.
- Use clear, readable Python code and standard-library modules only unless a
  dependency is explicitly requested.
- Keep functions small and use functions to organize behavior.
- Preserve working code when making changes; avoid rewrites unrelated to the
  requested feature or bug.

## Student Grade Calculator

- Represent each student as a dictionary with exactly these keys:
  `name`, `id`, `test1`, `test2`, `test3`, `average`, `grade`.
- Keep records in a list of dictionaries.
- Use `student_grades.txt` as the pipe-delimited data file.
- Use this record format:
  `name|id|test1|test2|test3|average|grade`
- Format stored and displayed scores to two decimal places.
- Calculate averages as `(test1 + test2 + test3) / 3`.
- Use these letter-grade boundaries: A >= 90, B >= 80, C >= 70,
  D >= 60, F below 60.
- Validate test scores as numbers in the range 0 through 100.
- Search student names case-insensitively.
- Support multiple student entries during one run and exit by entering `ESC`
  or selecting the explicit Exit menu item.
- Load records when the program starts and save records on explicit save or
  exit.
- Use user-friendly messages and handle file I/O errors with `try`/`except`.

## Validation

- Check Python syntax with `python -m py_compile test.py`.
- Use focused checks for average calculation, letter-grade boundaries,
  case-insensitive search, statistics, and pipe-delimited persistence.
- Do not add test frameworks or dependencies for small validation changes.
