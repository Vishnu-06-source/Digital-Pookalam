import turtle
import math
screen = turtle.Screen()
screen.bgcolor("sienna")  # Set background color
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
# Helper to draw circle with filled color
def draw_circle(radius, color):
    t.up()
    t.goto(0, -radius)
    t.down()
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
# Draw outer black border
draw_circle(250, "brown")
# Draw main yellow-orange circle
draw_circle(215, "#ffa500")  # orange
draw_circle(180, "yellow")
draw_circle(145, "DarkGoldenrod")

# Draw the green zigzag/star pattern
def draw_star_pattern():
    t.up()
    t.goto(0, 0)
    t.down()
    t.pensize(14)
    t.pencolor("green")
    for i in range(6):
        t.setheading(i*60 + 30)
        t.forward(120)
        t.right(100)
        t.forward(75)
        t.right(80)
        t.up()
        t.goto(0, 0)
        t.down()
    t.pensize(1)
draw_star_pattern()
# Draw alternating orange/yellow flower petals as polygons
def draw_petals():
    for i in range(6):
        t.up()
        t.goto(0, 0)
        t.seth(i*60 + 30)
        t.forward(30)
        t.down()
        t.seth(i*60 + 30)
        color = "#ffa500" if i % 2 == 0 else "yellow"
        t.fillcolor(color)
        t.begin_fill()
        for _ in range(2):
            t.forward(90)
            t.right(100)
            t.forward(75)
            t.right(80)
        t.goto(0,0)
        t.end_fill()
draw_petals()
# Draw central flower (small circle)
t.up()
t.goto(-5,-12)
t.down()
t.fillcolor("white")
t.begin_fill()
t.circle(13)
t.end_fill()
t.up()
t.goto(-2, -7)
t.down()
t.fillcolor("violet")
t.begin_fill()
t.circle(8)
t.end_fill()
t.hideturtle()
turtle.done()

