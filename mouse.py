import turtle
import math

screen = turtle.Screen()
screen.setup(700, 500)
screen.bgcolor("white")
screen.title("Mouse")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)
pen.color("black")

def oval(cx, cy, rx, ry, fill):
    pen.penup()
    pen.goto(cx + rx, cy)
    pen.pendown()
    pen.fillcolor(fill)
    pen.begin_fill()
    for angle in range(361):
        a = math.radians(angle)
        pen.goto(cx + rx * math.cos(a), cy + ry * math.sin(a))
    pen.end_fill()

# Tail
pen.penup()
pen.goto(-75, -10)
pen.pendown()
pen.pensize(5)
for point in [(-105, -25), (-130, -18), (-150, 0)]:
    pen.goto(point)
pen.pensize(3)

# Body and ears
oval(-25, -5, 70, 42, "lightgray")
oval(30, 35, 22, 22, "lightgray")
oval(67, 33, 19, 19, "lightgray")
oval(30, 35, 12, 12, "pink")
oval(67, 33, 10, 10, "pink")

# Head
oval(48, 0, 42, 36, "lightgray")

# Eye and nose
pen.penup()
pen.goto(72, 12)
pen.dot(8, "black")
pen.goto(88, 0)
pen.dot(12, "pink")

# Whiskers
pen.pensize(2)
for start, end in [
    ((85, 2), (120, 14)),
    ((85, 0), (123, 0)),
    ((85, -2), (120, -14)),
]:
    pen.penup()
    pen.goto(start)
    pen.pendown()
    pen.goto(end)

# Feet
oval(-45, -42, 18, 7, "gray")
oval(5, -42, 18, 7, "gray")

pen.hideturtle()
turtle.done()