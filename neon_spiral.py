import turtle
import colorsys
import random

# Window
screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("Neon Rainbow Spiral")
screen.tracer(0)

# Drawing pen
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.hideturtle()

# Stars in background
star = turtle.Turtle()
star.speed(0)
star.hideturtle()
star.penup()

for _ in range(150):
    x = random.randint(-440, 440)
    y = random.randint(-340, 340)
    size = random.randint(1, 4)

    star.goto(x, y)
    star.dot(size, "white")

# Rainbow spiral
for i in range(500):
    red, green, blue = colorsys.hsv_to_rgb(i / 500, 1, 1)

    pen.pencolor(red, green, blue)
    pen.forward(i * 0.7)
    pen.right(59)
    pen.width((i % 5) + 1)

    screen.update()

# Title text
title = turtle.Turtle()
title.color("white")
title.hideturtle()
title.penup()
title.goto(0, -315)

title.write(
    "✨ NEON RAINBOW SPIRAL ✨",
    align="center",
    font=("Arial", 18, "bold")
)

screen.update()
turtle.done()
