import math
angle =[0,30,45,60,90]

for i in angle :
    sin_value = math.sin(math.radians(i))
    print(f"sine of {i}° = {sin_value:.2f}")
