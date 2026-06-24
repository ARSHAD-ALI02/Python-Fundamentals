# Understanding Control flow In Python

import sys
student_name = input("Enter Your Name: ")
student_marks = int( input("Enter Marks Out Of 100: "))

if student_marks < 0 or student_marks > 100:
    print("Invalid Marks Entered")
    sys.exit()

elif  student_marks >= 90:
    grade = "A+ (Outstanding)"

elif student_marks >= 80:
    grade = "A (Excellent)"

elif student_marks >= 70: 
    grade = "B (Good)"

elif student_marks >= 60:
    grade = "C (Average)"

elif student_marks >= 50:
    grade = "D (Pass)"

else:
    grade = "F (Fail)"

status = "PASSED" if student_marks >=50 else "FAILED"

print(f"{'Student:':<10} {student_name}")
print(f"{'Marks:':<10} {student_marks}/100")
print(f"{'Grade:':<10} {grade}")
print(f"{'Status:':<10} {status}")




