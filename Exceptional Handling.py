# Understanding Exceptional Handling
'''
def get_int_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Enter Integer Number")


def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Enter Any Decimal Value")


def get_bounded_int(prompt, min_val, max_val):
    while True:
        value = get_int_input(prompt)

        if min_val<= value <=max_val:
            return value
        else:
            print(f"Marks must between {min_val} and {max_val}")


age = get_int_input("Enter Your Age: ")
print(f"Your Age Is: {age}")

decimal = get_float_input("Enter Your Result Percentage: ")
print(f"Your Percentage Is: {decimal}")

marks = get_bounded_int("Enter marks: ", 0, 100)
print(f"Your Marks Is: {marks}")
'''


# Gemini Task
def checking_trainer(prompt):
    trainers = {"Ali": 1500, "Sara": 2000, "Zain": 1800}
    while True:
        try:
            trainer_name = input(prompt)
            rate = trainers[trainer_name]
            return rate
        except KeyError:
            print("Trainer Not found:) ")


rate = checking_trainer("Enter Tainer Name: ")
print(f"The Rate Is: {rate}")

        







   




        

