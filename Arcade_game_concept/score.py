from turtle import Turtle 



class Score(Turtle) :
    def __init__(self,positions,player):
        super().__init__()
        self.score = 0
        self.player = player
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(positions)
        self.write(f"{self.player} {self.score}", align="center", font=("Courier", 30, "bold"))

    def score_update(self) :
        self.score += 1 
        self.clear()
        self.write(f"{self.player}: {self.score}", align="center", font=("Courier", 24, "bold"))