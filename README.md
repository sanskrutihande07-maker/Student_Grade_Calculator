# Student Grade Calculator

## Project Overview

The Student Grade Calculator is a Python-based application that calculates a student's grade based on marks entered by the user. It validates input, assigns grades according to predefined criteria, and displays encouraging messages for each grade. The project was developed using Jupyter Notebook and exported as a Python file for submission.

## Objectives

* Learn and implement if-elif-else statements.
* Understand functions and code reusability.
* Practice input validation and error handling.
* Use while loops to handle invalid inputs.
* Create a user-friendly grading system.

## Grading Logic

| Marks  | Grade |
| ------ | ----- |
| 90-100 | A     |
| 80-89  | B     |
| 70-79  | C     |
| 60-69  | D     |
| 0-59   | F     |

## Features

* Accepts student name and marks as input.
* Validates marks to ensure they are between 0 and 100.
* Uses if-elif-else statements for grading.
* Uses a function to calculate grade and message.
* Uses a while loop to handle invalid inputs.
* Handles non-numeric input using try-except.
* Displays encouraging messages based on grades.

## Setup Instructions

1. Install Python 3 and Jupyter Notebook (or Anaconda).
2. Launch Jupyter Notebook.
3. Create or open the notebook containing the code.
4. Write and test the program in Jupyter Notebook.
5. Export the notebook as a Python file (`grade_calculator.py`) using:

   * File → Download as → Python (.py)
6. Open a terminal or command prompt in the project directory.
7. Run the program using:

```bash
python grade_calculator.py
```

## Code Structure

### Function Used

`calculate_grade(marks)`

This function determines the student's grade and returns an encouraging message.

### Input Validation

A while loop ensures that marks entered are between 0 and 100.

### Error Handling

The program uses try-except blocks to handle invalid or non-numeric inputs.

## Files Included

* grade_calculator.py
* README.md
* test_cases.txt
* screenshots/

## Screenshots

The screenshots folder contains:

* Grade A output
* Grade B output
* Invalid marks input
* Non-numeric input example

## Testing Evidence

### Test Case 1

Input:

* Name: sanskruti
* Marks: 95

Output:

* Grade: A
* Message: Excellent! Keep shining! 🌟

### Test Case 2

Input:

* Name: sayli
* Marks: 85

Output:

* Grade: B
* Message: Very Good! Keep it up! 👍

### Test Case 3

Input:

* Marks: 120

Output:

* Marks must be between 0 and 100.

### Test Case 4

Input:

* Marks: abc

Output:

* Please enter a valid number.

## Requirements

* Python 3.x
* Jupyter Notebook

## Author

Sanskruti Hande
