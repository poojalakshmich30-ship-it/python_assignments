# Group students by department and randomly choose a team.
import random
from datetime import date

students = [
    {"name": "Anita", "department": "MCA", "marks": 85},
    {"name": "Rahul", "department": "MCA", "marks": 78},
    {"name": "Priya", "department": "MCA", "marks": 92},
    {"name": "Kiran", "department": "BCA", "marks": 80},
    {"name": "Meena", "department": "BCA", "marks": 88}
]
team_size = int(input("Enter team size: "))
departments = {}
for student in students:
    departments.setdefault(student["department"], []).append(student)

for department, members in departments.items():
    if len(members) >= team_size:
        team = random.sample(members, team_size)
        marks = [student["marks"] for student in team]
        print("\nDepartment:", department)
        print("Selected team:", [student["name"] for student in team])
        print("Total marks:", sum(marks))
        print("Average marks:", sum(marks) / len(marks))
        print("Allocation date:", date.today())
