from turtle import *

class Paddle :
    def __init__(self,positions):
         
        self.first_paddle = Turtle()
        self.first_paddle.penup()
        self.first_paddle.shape("square")
        self.first_paddle.color("white")
        self.first_paddle.shapesize(5,1)
        self.first_paddle.goto(positions)

    def up(self) :
        new_y = self.first_paddle.ycor() + 20
        self.first_paddle.goto(self.first_paddle.xcor(), new_y)
    def down(self) :
        new_y = self.first_paddle.ycor() - 20
        self.first_paddle.goto(self.first_paddle.xcor(), new_y)
        
