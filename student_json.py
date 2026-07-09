import json

class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def to_dict(self):
        return {
            "ID": self.student_id,
            "Name": self.name,
            "Marks": self.marks
        }

# Create student objects
student1 = Student(101, "Thanuja", 95)
student2 = Student(102, "Rahul", 88)

# Save to JSON file
students = [student1.to_dict(), student2.to_dict()]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student data saved successfully.")

# Read from JSON file
with open("students.json", "r") as file:
    data = json.load(file)

print("\nStudent Details:")
for student in data:
    print("ID:", student["ID"])
    print("Name:", student["Name"])
    print("Marks:", student["Marks"])
    print()
