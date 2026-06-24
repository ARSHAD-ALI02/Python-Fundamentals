# Understanding Lists and Loops with Functions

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
    

def get_stats(mark_list):
    avg = sum(mark_list) / len(mark_list)
    maximum = max(mark_list)
    minimum = min(mark_list)

    return avg, maximum, minimum

def print_report(names, marks, grade):
    for i, (names, marks, grade) in enumerate(zip(names, marks, grade ), start=1):
        print(f"{i}. {names:<15} {marks}/100 {grade}")


# ---------------------------------------------------

total_student = int(input("Enter Total Students In Integer: "))

std_names = []
std_marks = []
std_grade = []

for std in range(total_student):
    name = input(f"Enter Student Name {std + 1}: ")
    marks = int(input(f"Enter {name} Marks Out of 100: "))
    grade = get_grade(marks)
    
    if grade is None:
        print("Invalid marks. Skipping.")
        continue


    std_names.append(name)
    std_marks.append(marks)
    std_grade.append(grade)




print("\n===== Receipt =====")

print_report(std_names, std_marks, std_grade) 

print("--------------------------")

average, highest, lowest = get_stats(std_marks)
print(f"{'Class Average:':<15} {average:.2f}")
print(f"{'Class highest:':<15} {highest}")
print(f"{'Class lowest:':<15} {lowest}")






    
