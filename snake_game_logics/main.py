from turtle import *
from snake import *
from food import *
from score import *
import time
screen = Screen()
screen.setup(500,500)
screen.title("Kaalvex ko snake game kwahahah")
screen.bgcolor("black")
scorew = Score()
over = Turtle()
over.hideturtle()
over.penup()
over.color("white")
over.goto(0,0)
over.shapesize(4,4)


screen.tracer(0)

# snake_segment_1 = Turtle()
# snake_segment_1.color('white')
# snake_segment_1.shape("square")




# snake_segment_2 = Turtle()
# snake_segment_2.color('white')
# snake_segment_2.shape("square")                        it will be difficult to like this so we will do in short and effective way 
# snake_segment_2.goto(-20,0)





# snake_segment_3 = Turtle()
# snake_segment_3.color('white')
# snake_segment_3.shape("square")
# snake_segment_3.goto(-40,0)

#usinmg the for loop below 

border = 245
snake =Snake()
food = Food()

game_on = True
screen.listen()
screen.onkeypress(snake.up, "Up")
screen.onkeypress(snake.down, "Down")
screen.onkeypress(snake.move_right,"Right")
screen.onkeypress(snake.move_left, "Left")
while game_on :
    screen.update()
    time.sleep(0.1)
    snake.move()
    # if snake.segments[0].xcor() or snake.segments[0].ycor() >= border :
    #     snake.write("GAME OVER", align="center", font=("Arial", 24, "bold"))
    #     break

    if snake.segments[0].distance(food) < 15 :
        food.new_loc_food()
        snake.extend()
        scorew.score_update()
        
    
    if snake.segments[0].xcor() > 245 or snake.segments[0].xcor() < -245 or snake.segments[0].ycor() < -245 or snake.segments[0].ycor() > 245 :
        scorew.high_score()
        snake.reset_snake()
        


    for segment in snake.segments[1:] :
        
        if snake.segments[0].distance(segment) < 10 :
           scorew.high_score() 
           snake.reset_snake()
           

    
    

        
    








screen.exitonclick()


