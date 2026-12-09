from random import *
from turtle import *
safu = Turtle()
safu.shape("turtle")
safu.speed(34)
colormode(255)
def ran_color() :
    r = randint(0,255)
    g = randint(0,255)
    b = randint(0,255)
    random_color = (r , g , b)
    return random_color
def spinography():
    for i in range(100) :
        safu.circle(100)
        safu.left(10)
        safu.pencolor(ran_color())

spinography()






screen = Screen()
screen.exitonclick()