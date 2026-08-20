import random

positive_messages = [
    "You will have an amazing day full of little happy surprises.",
    "Great opportunities are waiting for you just around the corner.",
    "Your hard work will soon bring you wonderful rewards.",
    "Today is your lucky day, everything will go smoothly for you.",
    "Good luck follows you wherever you go from now on.",
    "You are capable of achieving anything you set your mind to."
]


name = input("Please enter your name: ")

random_msg = random.choice(positive_messages)

print(f"\nDear {name}, {random_msg}")