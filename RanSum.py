import random

num1= [1,2,3,4,5,6]
num2= [7,8,9,10,11,12]
num = num1 + num2
selected_num1 = random.choice(num1)
selected_num2 = random.choice(num2)

def add_random(a, b):
    total = a + b
    return total

selected_sum = add_random(selected_num1, selected_num2)
print("Random selected numbers:", selected_num1, "and", selected_num2)
print("Random selected sum number:", selected_sum)