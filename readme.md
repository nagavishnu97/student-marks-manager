# Student Marks Management System

A lightweight command-line Python application for managing student records and marks, backed by local JSON storage with atomic file writes.

## Features

- **Add Student:** Creates a new record with a unique ID, name, and marks validated between `0` and `100`.
- **Search Student:** Looks up and displays a student record by ID.
- **Update Student:** Modifies an existing student's name or marks.
- **Delete Student:** Removes a student record by ID.
- **Calculate Average:** Computes and displays the class average marks.
- **Find Topper:** Identifies and displays the student with the highest marks.

## Project Structure

```text
.
├── app.py           # CLI entry point and menu loop
├── operations.py    # Core CRUD and analytics logic
├── storage.py       # JSON persistence layer with atomic writes
└── students.json    # Auto-generated data store (created on first save)