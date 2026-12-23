from storage import load_students,save_students
def add_student():
    students=load_students()
    student_id=input("enter student id:").strip()
    if not student_id:
        print("student id cannot be empty")
        return 
    if any(s["id"]==student_id for s in students):
        print("student id already exists")
        return 
    name=input("enter student name:").strip()
    if not name:
        print("name cannot be empty")
        return
    try:
        marks=float(input("Enter marks(0-100):"))
        if not 0<=marks<=100:
            print("marks must be between 0 and 100.")
            return 
    except ValueError:
        print("invalid marks.enter a number")
        return 
    students.append({
        "id":student_id,
        "name":name,
        "marks":marks
    })
    save_students(students)
    print("student added succesfully!")

def search_student():
    students=load_students
    student_id=input("enter student id:").strip()
    for student in students:
        if(student["id"]==student_id):
            print(student)
            return
    print("Student not found")
def update_student():
    students=load_students()
    student_id=input("enter student id:").strip()
    for student in students:
        if(student["id"]==student_id):
            print(student)
            col=input("enter column to change:").strip()
            if col=="marks":
                try:
                    marks = float(input("enter marks:"))

                    if not 0 <= marks <= 100:
                        print("Marks must be between 0 and 100.")
                        return

                    student["marks"] = marks

                except ValueError:
                    print("Invalid marks.")
                    return
            else:
                val=input("enter name:")
                student["name"]=val
            print("updated!")
            print(student)
            save_students(students)
            return
    print("student not found")            
def delete_student():
    students = load_students()
    student_id = input("Enter student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")
def calculate_average():
    students=load_students()
    if not students:
        print("no student records available")
        return 
    average=sum(s["marks"] for s in students)/len(students)
    print(f"class average:{average:.2f}")
def find_topper():
    students=load_students()
    if not students:
            print("no student records available")
            return
    topper=max(students,key=lambda s:s["marks"])
    print("Class Topper:")
    print(f"Name: {topper['name']}")
    print(f"ID: {topper['id']}")
    print(f"Marks: {topper['marks']}")
