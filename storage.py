import json
import os
DATA_FILE="students.json"
def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE,"r",encoding="utf-8") as file:
            students=json.load(file)
        if not isinstance(students,list):
            raise ValueError("json must contain a list of students.")
        for student in students:
            if not isinstance(student,dict):
                raise ValueError("invalid student record in json.")
        return students
    except json.JSONDecodeError as error:
        raise ValueError(f"malformed json file data was not modified:{error}") from error
def save_students(students):
    temp_file=DATA_FILE+".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_file, DATA_FILE)

    except OSError:
        if os.path.exists(temp_file):
            os.remove(temp_file)
        raise