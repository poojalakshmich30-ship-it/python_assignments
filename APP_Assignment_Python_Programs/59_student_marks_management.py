# Validate student name and marks, then save valid records to a text file.
class InvalidMarksError(Exception):
    pass

while True:
    try:
        name = input("Enter student name: ").strip()
        assert name != "", "Student name cannot be empty"

        marks_text = input("Enter marks (0 to 100): ")
        marks = float(marks_text)
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        with open("student_records.txt", "a") as file:
            file.write(name + "," + str(marks) + "\n")
        print("Record saved successfully")
    except AssertionError as error:
        print("Name error:", error)
    except ValueError:
        print("Please enter marks as a number")
    except InvalidMarksError as error:
        print("Marks error:", error)
    finally:
        print("Record processing finished")

    again = input("Enter another student? (yes/no): ").lower()
    if again != "yes":
        break
