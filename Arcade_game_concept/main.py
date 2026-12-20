from turtle import *
from paddle_move import *
from ball import *
import time 
from score import *
screen = Screen()
screen.listen()
screen.setup(800,600)
screen.bgcolor("black")
screen.title("Pong ARcade game by Kaalvex")
screen.tracer(0)
pad_1 = Paddle((-375,0))
pad_2 = Paddle((375,0))
score_1 = Score((-230,250),"playerA")
score_2 = Score((230,250),"playerB")
ball_1 = Ball()

screen.onkeypress(pad_1.up, "Up")
screen.onkeypress(pad_1.down, "Down")
screen.onkeypress(pad_2.up, "w")
screen.onkeypress(pad_2.down, "s")


is_game_on = True

while is_game_on :
    time.sleep(ball_1.ball_speed)
    ball_1.move()
    screen.update()
    if ball_1.ycor() > 280 or ball_1.ycor() < -280 :
        ball_1.bounce_y()
    if ball_1.distance(pad_2.first_paddle) < 50 and ball_1.xcor() > 345 or ball_1.distance(pad_1.first_paddle) < 50 and ball_1.xcor() < -345:
        ball_1.bounce_x()

    if ball_1.xcor() > 380 :
        ball_1.reset_ball()
        score_1.score_update()

    if ball_1.xcor() < -380 :
        ball_1.reset_ball()
        score_2.score_update()
    
        



























screen.exitonclick()