from turtle import *
from random import *
screen = Screen()
screen.setup(600,600)
colors = ["red", "blue", "green", "orange"]
y_positions = [-90, -30, 30, 90]
all_turtles = []


for index in range(len(colors)):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[index])
    new_turtle.penup()
    new_turtle.goto(x=-250, y=y_positions[index])
    all_turtles.append(new_turtle)

is_race_on = True
finish_line = 250 


while is_race_on:
    for turtle in all_turtles:
  
        if turtle.xcor() >= finish_line:
            is_race_on = False
            winning_color = turtle.pencolor()
            print(f"The winner is the {winning_color} turtle!")
            break 

       
        random_distance = random.randint(1, 10)
        turtle.forward(random_distance)

screen.exitonclick()



