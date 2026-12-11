import random
from turtle import *
import colorgram

colormode(255)
color = colorgram.extract("images.jpg", 6)
rgb_color = []
for i in color:
    r = i.rgb.r
    g = i.rgb.g
    b = i.rgb.b
    new = (r, g, b)
    rgb_color.append(new)

safu = Turtle()
safu.shape("turtle")
safu.pensize(10)
safu.penup()
safu.speed(0)

for i in range(1, 101):
    safu.pencolor(random.choice(rgb_color))
    safu.dot(20)
    safu.forward(45)

    if i % 10 == 0:
        safu.setheading(90)
        safu.forward(45)
        safu.setheading(180)
        safu.forward(45 * 10)
        safu.setheading(0)

screen = Screen()
screen.exitonclick()