from art import logo


def calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        return num1 / num2
    else:
        return "Invalid Operator"


print(logo)
first_number = float(input("What's the first number?: "))

should_continue = True
while should_continue:
    print("+\n-\n*\n/")
    operation = input("Pick an operation: ")
    other_number = float(input("What's the next number?: "))
    equals = calculator(first_number, other_number, operation)

    print(f"{first_number} {operation} {other_number} = {equals}")

    proceed = input(f"Type 'y' to continue calculating with {equals}, or type 'n' to start a new calculation: ").lower()
    if proceed == "y":
        first_number = equals
    else:
        should_continue = False