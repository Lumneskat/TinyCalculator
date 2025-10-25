logo = r"""
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

def operations(n1, op, n2):
    result = calculator[op](n1, n2)
    print(result)
    return result


calculator = {"+": add,
              "-": subtract,
              "*": multiply,
              "/": divide
              }
keep_operations = True
new_operations = True
saved_num = None
print(logo)

while new_operations:
    first_num = int(input("First number: "))
    operation = input("Operation: ")
    second_num = int(input("Second number: "))

    saved_num = operations(first_num, operation, second_num)

    answer = input("Do you want to keep? (y/n)").lower()
    if answer == "y":
        keep_operations = True
        new_operations = False
    elif answer == "n":
        keep_operations = False
        new_operations = True

while keep_operations:
    first_num = saved_num
    print(first_num)
    operation = input("Operation: ")
    second_num = int(input("Second number: "))

    operations(first_num, operation, second_num)

    answer = input("Do you want to keep? (y/n)").lower()
    if answer == "y":
        keep_operations = True
        new_operations = False
    elif answer == "n":
        keep_operations = False
        new_operations = True