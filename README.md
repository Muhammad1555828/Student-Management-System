# Student Management System

A beginner-friendly Python command-line project for managing student academic records.

## Features
- Add, view, search, update, and delete student records
- Validate subject marks from 0 to 100
- Calculate total, percentage, grade, and pass/fail status
- Generate class performance and pass/fail reports
- Rank students by percentage
- Save records locally in a JSON file
- Export records to CSV for spreadsheet applications
- Includes automated unit tests

## Requirements
- Python 3.8 or newer
- No third-party packages required

## How to run
1. Download or clone this repository.
2. Open the project folder in a terminal or Python IDE.
3. Run:

   ```bash
   python student_management.py
   ```

The program creates `student_results.json` when the first student is added. CSV export creates `student_results.csv`.

## Run tests

```bash
python -m unittest -v
```

## Data note
The JSON and CSV files contain student information. Use fictional sample records in public repositories. Do not upload real students' personal information.

## Learning topics
Python functions, loops, conditions, input validation, JSON, CSV, sorting, and unit testing.
