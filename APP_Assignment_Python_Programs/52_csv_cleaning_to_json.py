# Clean CSV rows and save valid employee records as JSON.
import csv
import json
from io import StringIO

csv_text = """name,age,salary
Anita,25,45000
Rahul,  ,50000
Priya,28,62000
Kiran,thirty,40000
"""
reader = csv.DictReader(StringIO(csv_text))
clean_records = []
for row in reader:
    # Remove spaces from each text field.
    row = {key: value.strip() for key, value in row.items()}
    try:
        if not row["age"] or not row["salary"]:
            continue
        age = int(row["age"])
        salary = float(row["salary"])
        clean_records.append({
            "name": row["name"],
            "age": age,
            "salary": salary
        })
    except ValueError:
        print("Skipping invalid row:", row)

with open("cleaned_employees.json", "w") as file:
    json.dump(clean_records, file, indent=4)
print("Clean records:", clean_records)
print("Saved to cleaned_employees.json")
