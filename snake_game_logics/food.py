from turtle import * 
from random import *

# class Food :

#     def __init__(self):
#         self.food = Turtle()
#         self.food.shape("circle")                   we did this without inheritance but 
                                                    #we are also learning inheritance so we will use that concept
#         self.food.color("red")
#         self.food.shapesize(0.4,0.4)

class Food(Turtle) :
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("red")
        self.shapesize(0.5,0.5)
        self.new_loc_food()

    def new_loc_food(self) :
        randomx= randint(-240,240)
        randomy= randint(-240,240)
        self.goto(randomx,randomy)
