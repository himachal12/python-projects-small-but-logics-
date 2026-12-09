
from turtle import *
from random import *

safu = Turtle()
safu.shape("turtle")
safu.width(30)
safu.speed(5)
colormode(255)        #here this is not assocviated with any kind of the turtle object so i got an erro when i tried to do the safu.colormode 
movements = [
    lambda : safu.forward(30),
    lambda : safu.backward(20),
    lambda : safu.right(30),
    lambda : safu.left(45),
    lambda : safu.tilt(34),
    lambda : safu.forward(45)
]

def ran_color() :
    r = randint(0,255)
    g = randint(0,255)
    b = randint(0,255)
    random_color = (r , g , b)
    return random_color

for i in range (100) :
    safu.pencolor(ran_color())
    choice(movements)()




screen = Screen()
screen.exitonclick()