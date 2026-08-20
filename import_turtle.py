import turtle
import math

# basic screen settings
screen = turtle.Screen()
screen.title("Static Analog Clock Face")
screen.bgcolor("white")
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()
center_x, center_y = 0, 0
radius = 200

# 1. 绘制表盘外圈
pen.penup()
pen.goto(center_x, center_y - radius)
pen.pendown()
pen.pencolor("black")
pen.pensize(4)
pen.circle(radius)

# 2. 循环绘制12小时刻度 + 数字 （核心循环逻辑）
for hour in range(1, 13):
    # 钟表角度换算：0度朝右，钟表起始朝上需偏移90°，每小时30°
    angle = math.radians(90 - hour * 30)
    # 刻度起点坐标
    x_mark_start = center_x + (radius - 20) * math.cos(angle)
    y_mark_start = center_y + (radius - 20) * math.sin(angle)
    # 刻度终点坐标
    x_mark_end = center_x + radius * math.cos(angle)
    y_mark_end = center_y + radius * math.sin(angle)

    # 绘制刻度线
    pen.penup()
    pen.goto(x_mark_start, y_mark_start)
    pen.pendown()
    pen.pencolor("darkblue")
    pen.pensize(3)
    pen.goto(x_mark_end, y_mark_end)

    # 摆放数字（write() 实现文字）
    num_radius = radius - 45
    x_num = center_x + num_radius * math.cos(angle)
    y_num = center_y + num_radius * math.sin(angle)
    pen.penup()
    pen.goto(x_num - 8, y_num - 12)
    pen.pencolor("red")
    pen.write(str(hour), font=("Arial", 18, "bold"))

# 3. 绘制中心点装饰
pen.penup()
pen.goto(center_x, center_y - 8)
pen.pendown()
pen.fillcolor("black")
pen.begin_fill()
pen.circle(8)
pen.end_fill()

# 4. 装饰指针（静态装饰，不走时）
# 时针
pen.penup()
pen.goto(center_x, center_y)
pen.setheading(90)
pen.pencolor("black")
pen.pensize(6)
pen.pendown()
pen.forward(90)
# 分针
pen.penup()
pen.goto(center_x, center_y)
pen.setheading(0)
pen.pensize(3)
pen.pendown()
pen.forward(130)

turtle.done()