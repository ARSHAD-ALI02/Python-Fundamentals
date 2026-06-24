# Understanding Dictionaries Data Structure
def get_grade(marks):

    if marks < 0 or marks > 100:
        return None 
    elif marks >= 90:
        return  "A+ (Outstanding)"
    elif marks >= 80:
        return  "A (Excellent)"
    elif marks >= 70: 
        return  "B (Good)"
    elif marks >= 60:
        return  "C (Average)"
    elif marks >= 50:
        return  "D (Pass)"
    else:
        return "F (Fail)"
    

def get_stats(students):
    marks_extract = [std["marks"] for std in students]
    avg = sum(marks_extract) / len(marks_extract)
    maximum = max(marks_extract)
    minimum = min(marks_extract)

    return avg, maximum, minimum

def print_report(students):
    for i, std in enumerate(students, start=1):
        print(f"{i}.{std['name']:<15} {std['marks']}/100 {std['grade']}")

        

    
#----------------------------------------------------
students = []

total_student = int(input("Enter Total Students In Integer: "))

for std in range(total_student):
    name = input(f"Enter Student Name {std + 1}: ")
    marks = int(input(f"Enter {name} Marks Out of 100: "))
    grade = get_grade(marks)
    
    if grade is None:
        print("Invalid marks. Skipping.")
        continue

    students.append({"name": name, "marks": marks, "grade": grade})

print("\n===== Grade Report =====")
print_report(students)
print("--------------------------")
average, highest, lowest = get_stats(students)

print(f"{'Class Average:':<15} {average:.2f}")
print(f"{'Class highest:':<15} {highest}")
print(f"{'Class lowest:':<15} {lowest}")
