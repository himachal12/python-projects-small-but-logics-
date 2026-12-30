from turtle import *
from tkinter import *
from tkinter import messagebox
import pandas as pd
screen = Screen()

state = Turtle()
image = "blank_states_img.gif"
score = 0 
score_text = Turtle()
score_text.hideturtle()
score_text.penup()
score_text.goto(-364, 289)
score_text.write(f"You guessed {score} state out of 50", align="left", font=("Arial", 14, "bold"))

screen.addshape(image)

state.shape(image)
data = pd.read_csv("50_states.csv")
states = data["state"]
state_list = []
guessed_state = []
unguessed_state = []
for list in states :
    state_list.append(list)


print(state_list)
game_on = True
while game_on :
    answer_state = screen.textinput(title="guess the state and to cancle the game write exit " , prompt="whats another state name ")
    if answer_state is None:
        for missing in state_list :
             if missing not in guessed_state :
                  unguessed_state.append(missing)

        df = pd.DataFrame(unguessed_state)
        df.to_csv("unguessed state.csv ")
        break
    clean_answer = answer_state.strip().capitalize()
    if clean_answer =="Exit" :
                for missing in state_list :
                    if missing not in guessed_state :
                        unguessed_state.append(missing)
    
                df = pd.DataFrame(unguessed_state)
                df.to_csv("unguessed state.csv ")
                game_on = False
                break
    if clean_answer in state_list and clean_answer not in guessed_state :
        state_row = data[data["state"] == clean_answer]
        state_x = state_row["x"].values[0]
        state_y = state_row["y"].values[0]
        text = Turtle()
        
        text.hideturtle()
        text.penup() 
        text.goto(state_x,state_y)
        text.write(clean_answer)
        guessed_state.append(clean_answer)
        score += 1 
        score_text.clear()
        score_text.write(f"You guessed {score} state out of 50", align="left", font=("Arial", 14, "bold"))
    
    elif clean_answer not in state_list:
        messagebox.showinfo(title="Plz try again", message=f"The entered state {clean_answer} isnt the state of the US")
    
    elif clean_answer in guessed_state :
        messagebox.showinfo(title="Plz try again", message=f"The entered state {clean_answer} have alredy been guessed")

    if score == 50  :
        game_on = False
        messagebox.showinfo(title="Congratulations", message=f"congratulations you have completed the entire game ")
        














 

screen.exitonclick()