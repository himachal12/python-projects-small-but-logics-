print("welcome to the game ")
score = 0 
def game() :
    global score
    a = print("Compare A : neymar , a footballer , from brazil")
    b = print("Compare B : messi , a footballer , from argentina")
    choice = str(input("who has more followers on instagram ? type A or B : " )).lower()
    if choice == "a" :
        print("you are wrong")
    elif choice == "b" :
        print("you are correct")
        
        score += 1
        print("another round")
        ronaldo = print("Compare A : ronaldo , a footballer , from portugal")
        messi = print("Compare B : messi , a footballer , from argentina")
        choice = str(input("who has more followers on instagram ? type A or B : " )).lower()
        if choice == "a" :
            print("you are right")
            
            score += 1
            print("another round")
            kylian = print("Compare A : kylian , a footballer , from france")
            pele = print("Compare B : pele , a footballer , from brazil")
            choice = str(input("who has more followers on instagram ? type A or B : " )).lower()
            if choice == "a" :
                print("you are right")
                
                score += 1
                print(f"you have reached the end of the game and your score is {score} congrats")
            elif choice == "b" :
                print("you are wrong")
                print(f"your score is {score}")

        elif choice == "b" :
            print("you are wrong")
            print(f"your score is {score}")


        
game()