import random

scores = [random.randint(9, 25) for _ in range(15)]
print(f"Scores: {scores}")

i = count = 0
while i < len(scores):  
    if scores[i] > 20:
        count += 1
    i += 1

print(f"Number of scores above 20: {count}")
