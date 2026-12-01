print("welcome to the game ")
score = 0 
matchup = [ 
    ("neymar , a footballer , from brazil", "messi , a footballer , from argentina", "b"),
    ("ronaldo , a footballer , from portugal", "pele , a footballer , from brazil", "a"),
    ("kylian , a footballer , from france", "vini jr , a footballer , from brazil", "a")

   ]

for player_a , player_b , correct_answer in matchup :
    print(f"Compare A : {player_a}")
    print(f"Compare B : {player_b}")
    choice = str(input("who has more followers on instagram ? type A or B : " )).lower()
    if choice == correct_answer :
        print("you are correct")
        score += 1
        print(f"your score is {score}")
    else :
        print("you are wrong")
        print(f"your score is {score}")
        break
        print(f"your score is {score}")

