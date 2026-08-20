
age = int(input("Enter your age: "))
has_student_id = input("Do you have a student ID? (yes/no): ").lower()

discount_eligible = (age < 25) and (has_student_id == "yes")
special_access = (age < 18) or (age > 60)
if discount_eligible:
    print("You qualify for a discount.")
else:
    print("You are NOT eligible for a discount.")

if special_access:
    print("You have special access.")