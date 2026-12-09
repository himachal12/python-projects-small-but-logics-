# from turtle import *


# safu = Turtle()
# safu.shape("turtle")
# safu.forward(100)
# safu.left(90)
# safu.forward(100)
# safu.left(90)
# safu.forward(100)
# safu.left(90)
# safu.forward(100)
# screen = Screen()
# screen.exitonclick()

# using the for loop

from turtle import *
import random


color = ["red", "blue", "yellow"]
safu = Turtle()
safu.shape("turtle")
def shape(no_of_side):

    angle = 360/no_of_side                #angle banauna ko logic ho , yesma mathmatics ko logic xa , bujena vane just googlr it how much angle does each shape have 

    for i in range(no_of_side) :
        safu.forward(100)
        safu.right(angle)

for i in range (3,11) :
    safu.pencolor(random.choice(color))
    shape(i)                   #i give the no of side which ranges from the 3 to 10 

screen = Screen()
screen.exitonclick()