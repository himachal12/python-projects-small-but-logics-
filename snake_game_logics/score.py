from turtle import *
class Score :
    def __init__(self):
        self.score_text = Turtle()
        self.score_text.color("white")
        self.score_text.penup()
        self.score_text.hideturtle()
        self.score_text.goto(0, 215)
        self.score = 0
        with open("data.txt") as file :
            self.high_scorew =int(file.read())
        self.score_text.write(f'score : {self.score}  High score: {self.high_scorew} '        ,  align="center", font=("Arial", 16, "bold"))

    def score_update(self) :
        self.score += 1 
        self.score_text.clear()
        
        self.score_text.write(f'Score is  {self.score}  High score: {self.high_scorew}' ,  align="center", font=("Arial", 16, "bold"))

    def high_score(self) :
        if self.score > self.high_scorew :
             
            self.high_scorew = self.score
            with open("data.txt", mode = "w") as file :
                file.write(f'{self.high_scorew}')
        self.score = 0
        self.score_text.clear()

        self.score_text.write(f'Score is  {self.score}  High score: {self.high_scorew}' ,  align="center", font=("Arial", 16, "bold"))