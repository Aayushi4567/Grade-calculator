import numpy as np
import csv
import os

# subjects for a typical BCA semester
SUBJECTS = ["Python", "Mathematics", "DBMS", "Web Development", "Software Engineering"]

def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

def get_remarks(grade):
    remarks = {
        "A+": "Outstanding! Keep it up.",
        "A": "Excellent performance.",
        "B": "Good job, room for improvement.",
        "C": "Average, need to work harder.",
        "D": "Below average, please focus more.",
        "F": "Failed, need to retake the exam."
    }
    return remarks[grade]

def input_marks(student_name):
    print(f"\nEntering marks for: {student_name}")
    marks = []
    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"  Enter marks for {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("  Please enter marks between 0 and 100.")
            except ValueError:
                print("  Invalid input. Please enter a number.")
    return marks

def calculate_result(student_name, marks):
    marks_array = np.array(marks)

    average = np.mean(marks_array)
    highest = np.max(marks_array)
    lowest = np.min(marks_array)
    total = np.sum(marks_array)
    grade = get_grade(average)
    remarks = get_remarks(grade)

    return {
        "name": student_name,
        "marks": marks,
        "total": round(total, 2),
        "average": round(average, 2),
        "highest": highest,
        "lowest": lowest,
        "grade": grade,
        "remarks": remarks
    }

def display_result(result):
    print("\n" + "="*50)
    print(f"  RESULT FOR: {result['name'].upper()}")
    print("="*50)
    for i, subject in enumerate(SUBJECTS):
        print(f"  {subject:<25} {result['marks'][i]}")
    print("-"*50)
    print(f"  Total Marks       : {result['total']} / {len(SUBJECTS) * 100}")
    print(f"  Average           : {result['average']}")
    print(f"  Highest Mark      : {result['highest']}")
    print(f"  Lowest Mark       : {result['lowest']}")
    print(f"  Grade             : {result['grade']}")
    print(f"  Remarks           : {result['remarks']}")
    print("="*50)

def save_to_csv(results):
    filename = "student_results.csv"
    file_exists = os.path.exists(filename)

    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)

        # write header only if file is new
        if not file_exists:
            header = ["Student Name"] + SUBJECTS + ["Total", "Average", "Highest", "Lowest", "Grade", "Remarks"]
            writer.writerow(header)

        for result in results:
            row = [result["name"]] + result["marks"] + [
                result["total"],
                result["average"],
                result["highest"],
                result["lowest"],
                result["grade"],
                result["remarks"]
            ]
            writer.writerow(row)

    print(f"\nResults saved to '{filename}' successfully!")

def show_summary(results):
    print("\n" + "="*50)
    print("         CLASS SUMMARY")
    print("="*50)

    all_averages = np.array([r["average"] for r in results])

    print(f"  Total Students    : {len(results)}")
    print(f"  Class Average     : {round(np.mean(all_averages), 2)}")
    print(f"  Highest Average   : {round(np.max(all_averages), 2)}")
    print(f"  Lowest Average    : {round(np.min(all_averages), 2)}")

    print("\n  Grade Distribution:")
    grades = [r["grade"] for r in results]
    for grade in ["A+", "A", "B", "C", "D", "F"]:
        count = grades.count(grade)
        if count > 0:
            print(f"    {grade} : {count} student(s)")
    print("="*50)

def main():
    print("="*50)
    print("   STUDENT GRADE CALCULATOR")
    print("="*50)

    results = []

    while True:
        print("\nOptions:")
        print("  1. Add student")
        print("  2. View summary")
        print("  3. Save results to CSV")
        print("  4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if name:
                marks = input_marks(name)
                result = calculate_result(name, marks)
                display_result(result)
                results.append(result)
            else:
                print("Name cannot be empty.")

        elif choice == "2":
            if results:
                show_summary(results)
            else:
                print("No students added yet.")

        elif choice == "3":
            if results:
                save_to_csv(results)
            else:
                print("No results to save.")

        elif choice == "4":
            if results:
                save_choice = input("Save results before exiting? (y/n): ").strip().lower()
                if save_choice == "y":
                    save_to_csv(results)
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()