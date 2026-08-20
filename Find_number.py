num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
def find_greater(num1, num2):
    if num1 > num2:
        return f"{num1} is greater than {num2}"
    elif num2 > num1:
        return f"{num2} is greater than {num1}"
    else:
        return "The two numbers are equal"


print(find_greater(num1, num2))