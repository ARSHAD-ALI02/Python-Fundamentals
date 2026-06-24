# Understanding Function in python

def get_grade(marks):

    if marks < 0 or marks > 100:
        print("Invalid Marks Entered")
        None 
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
    

