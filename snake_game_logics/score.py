from turtle import *
class Score :
    def __init__(self):
        self.score_text = Turtle()
        self.score_text.color("white")
        self.score_text.penup()
        self.score_text.hideturtle()
        self.score_text.goto(0, 215)
        self.score = 0
        self.score_text.write(f'score is , {self.score}' ,  align="center", font=("Arial", 16, "bold"))

    def score_update(self) :
        self.score += 1 
        self.score_text.clear()
        self.score_text.write(f'Score is  {self.score}' ,  align="center", font=("Arial", 16, "bold"))
