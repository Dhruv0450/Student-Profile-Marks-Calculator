# Student Profile & Marks Calculator

A beginner-friendly command-line Python program that collects a student's profile details and marks in three subjects, then generates a formatted report with total marks and percentage.

> **Day 01** of my Python practice series.

---

## Features

- Accepts student details: name, age, course and college
- Takes marks (out of 100) for three subjects: Python, Mathematics, Computer Science
- Calculates total marks and percentage
- Prints a clean, formatted student report

---

## Concepts Practiced

- `print()` and `input()`
- Variables and data types (`str`, `int`, `float`)
- Type conversion with `int()` and `float()`
- Arithmetic operations
- f-strings and number formatting (`:.2f`)
- String repetition for formatted console output (`"=" * 40`)

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python student_profile.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

---

## Sample Output

**Input**

```
Enter your name: Rahul Sharma
Enter your age: 19
Enter your course: B.Tech CSE
Enter your college name: ABC Institute of Technology

Enter your marks (out of 100):
Python: 85
Mathematics: 78
Computer Science: 92
```

**Output**

```
========================================
          STUDENT REPORT
========================================
Name       : Rahul Sharma
Age        : 19
Course     : B.Tech CSE
College    : ABC Institute of Technology
----------------------------------------
Python          : 85.0/100
Mathematics     : 78.0/100
Computer Science: 92.0/100
----------------------------------------
Total Marks : 255.0/300
Percentage  : 85.00%
========================================
       REPORT GENERATED SUCCESSFULLY
========================================
```

---

## Possible Improvements

- Validate that marks are between 0 and 100
- Handle non-numeric input with `try` / `except`
- Add grade and pass/fail calculation
- Support more subjects using lists and loops
- Save the report to a file

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star!
