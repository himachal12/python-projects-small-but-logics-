from turtle import *
from random import *

safu = Turtle()
safu.shape("turtle")
safu.width(30)
safu.speed(45)
colour = ["red","darkred","crimson","firebrick", "indianred","salmon","coral","tomato","orangered","orange","darkorange","gold","yellow"]
movements = [
    lambda : safu.forward(30),
    lambda : safu.backward(20),
    lambda : safu.right(30),
    lambda : safu.left(45),
    lambda : safu.tilt(34),
    lambda : safu.forward(45)
]

for i in range (100) :
    safu.pencolor(choice(colour))
    choice(movements)()




screen = Screen()
screen.exitonclick()