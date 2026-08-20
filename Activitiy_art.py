import turtle

# Define valid options
valid_shapes = ["circle", "square", "triangle"]
valid_colors = ["red", "blue", "green", "yellow", "purple", "black"]
input_valid = True  # Boolean variable to track input validity

# Use walrus operator (:=) to assign + check shape input in one conditional
if (user_shape := input("Enter shape choice (circle, square, triangle): ").lower()) not in valid_shapes:
    print(f"Error: '{user_shape}' is not a valid shape!")
    input_valid = False

# Walrus operator for color input validation
if (user_color := input("Enter fill color choice: ").lower()) not in valid_colors:
    print(f"Error: '{user_color}' is not a valid color!")
    input_valid = False

# Only draw if both inputs are valid
if input_valid:
    # Ensure pen is down before drawing
    if not turtle.isdown():
        turtle.pendown()

    turtle.color(user_color)
    turtle.begin_fill()

    # Draw selected shape with if-elif-else
    if user_shape == "circle":
        turtle.circle(100)  # Radius = 100
    elif user_shape == "square":
        for _ in range(4):
            turtle.forward(150)
            turtle.right(90)
    elif user_shape == "triangle":
        for _ in range(3):
            turtle.forward(150)
            turtle.right(120)

    turtle.end_fill()
    turtle.hideturtle()
    turtle.done()
else:
    print("Program stopped due to invalid input(s).")