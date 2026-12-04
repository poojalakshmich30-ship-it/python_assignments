# Calculate total, average, highest and lowest marks for students.
students = {
    "Anita": [85, 90, 88],
    "Rahul": [78, 82, 80],
    "Priya": [92, 95, 91]
}
for name, marks in students.items():
    total = sum(marks)
    average = total / len(marks)
    print(name, "Total:", total, "Average:", round(average, 2),
          "Highest:", max(marks), "Lowest:", min(marks))
