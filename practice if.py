score = float(input("Please enter your exam score: "))

# 先判断分数是否超出合理范围
if score > 100:
    print("Invalid score")
elif score >= 90:
    print("Your grade is A.")
elif score >= 80:
    print("Your grade is B.")
elif score >= 70:
    print("Your grade is C.")
elif score >= 60:
    print("Your grade is D.")
else:
    print("Your grade is F.")