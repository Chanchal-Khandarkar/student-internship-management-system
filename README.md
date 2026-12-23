# Student & Internship Management System

A menu-driven Python console application to manage student records, internship registrations, attendance and academic performance. It uses only the Python standard library.

## Features
- Register, view, search, update and delete students
- Register students for internship programs
- Mark daily attendance and see attendance percentage
- Enter marks and view percentage, grade and topper
- Save records to JSON and keep an activity log

## Requirements
Python 3.10 or newer (needed for `match-case`). No packages to install.

## How to Run
```bash
python main.py
```
Use `python3` on macOS or Linux.

## Project Structure
```
student_internship_system/
├── main.py            # Menu and program entry point
├── README.md
├── .gitignore
└── sims/
    ├── __init__.py
    ├── models.py      # Person, Student, Internship classes
    ├── services.py    # One function per menu feature
    ├── storage.py     # JSON and log file handling
    └── validators.py  # Regex and input validation
```
A `data/` folder is created automatically to store `students.json` and `activity.log`.

## Menu Options
| No. | Option | No. | Option |
|---|---|---|---|
| 1 | Register student | 7 | Mark attendance |
| 2 | View all students | 8 | Enter marks |
| 3 | Search by ID | 9 | Performance report |
| 4 | Update student | 10 | Recent activity |
| 5 | Delete student | 11 | Exit |
| 6 | Internship registration | | |

## Input Rules
- **Student ID:** one letter followed by 2 to 6 digits, e.g. `C51`
- **Phone:** 10 digits starting with 6 to 9
- **Marks:** 0 to 100

## Internship Programs
| Code | Role | Company (sample) | Duration |
|---|---|---|---|
| PY01 | Python Developer | TechNova | 8 weeks |
| DS02 | Data Science | DataMinds | 12 weeks |
| WD03 | Web Development | WebCraft | 6 weeks |

## Grading
| Percentage | Grade |
|---|---|
| 75 and above | Distinction |
| 60 to below 75 | First Class |
| 40 to below 60 | Pass |
| Below 40 | Fail |

## Python Concepts Demonstrated
| Concept | Where |
|---|---|
| Input/output, type casting, `try/except/else` | `validators.py` |
| Conditions and nested `if` | `models.py`, `services.py` |
| `match-case`, `break`, `pass` | `main.py` |
| Loops, nested loops, `continue`, `range()` | `services.py` |
| Tuples, sets, dictionaries, comprehensions | `models.py`, `services.py` |
| Lambda, recursion, default arguments | `services.py` |
| Abstraction, inheritance, encapsulation, polymorphism | `models.py` |
| File handling, JSON, `finally` | `storage.py` |
| Date and time | `models.py`, `storage.py` |
| Regular expressions | `validators.py` |
| Iterator and generator | `StudentIterator`, `read_log()` |
