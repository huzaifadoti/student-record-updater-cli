import json
import csv
import argparse
import os


students = [
    {"Name": "Ali", "Marks": 85, "City": "Dubai"},
    {"Name": "Hamza", "Marks": 90, "City": "Lahore"},
    {"Name": "Sara", "Marks": 88, "City": "Peshawar"}
]


parser = argparse.ArgumentParser(description="Update student records in JSON and CSV")

parser.add_argument("Name", type=str, help="Student name to update")
parser.add_argument("Marks", type=int, help="Updated marks")
parser.add_argument("-c", "--city", type=str, default=None, help="Update city")
parser.add_argument("-v", "--verbose", action="store_true", help="Show detailed output")

arg = parser.parse_args()


if arg.verbose:
    print(f"Name: {arg.Name}")
    print(f"Marks: {arg.Marks}")
    print(f"City: {arg.city}")


if not os.path.exists("student.json"):
    with open("student.json", "w") as f:
        json.dump(students, f, indent=4)

if not os.path.exists("student.csv"):
    with open("student.csv", "w"):
        pass


def update_json():
    updated_list = []
    found = False

    with open("student.json", "r") as f:
        data = json.load(f)

    for student in data:
        if student["Name"] == arg.Name:
            found = True
            student["Marks"] = arg.Marks

            if arg.city:
                student["City"] = arg.city

        updated_list.append(student)

    if not found:
        print("Student not found in JSON")
        return

    with open("student.json", "w") as f:
        json.dump(updated_list, f, indent=4)

    print("JSON updated successfully!")


def update_csv():
    updated_list = []
    found = False

    with open("student.csv", "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if len(row) == 0:
                continue

            if row[0] == arg.Name:
                found = True
                row[1] = arg.Marks

                if arg.city:
                    row[2] = arg.city

            updated_list.append(row)

    if not found:
        print("Student not found in CSV")
        return

    with open("student.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(updated_list)

    print("CSV updated successfully!")


choice = input("Update in json or csv? ").strip().lower()

if choice == "json":
    update_json()

elif choice == "csv":
    update_csv()

else:
    print("Invalid choice")