MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def order() :
    
    global resources
    user_input = input("What would you like? (espresso/latte/cappuccino): ").lower()
    
    if user_input == "report" :
        print(f'water : {resources["water"]}ml')
        print(f'milk : {resources["milk"]}ml')
        print(f"coffee : {resources["coffee"]}g")
    elif user_input == "espresso" :
        espresso_resources()
       
    elif user_input == "latte" :
        latte_resources()
        
    elif user_input == "cappuccino" :
        cappuccino_resources()
       
    else :
        print("invalid input please try again")
        order()

   

    
    



def espresso_resources() :
    global resources 
    if resources["water"] >=50 and resources["coffee"] >= 18 :
        print(f"the cost of  is {MENU["espresso"]["cost"]}")
        print("please insert the coin")
        user_coin = float(input("please insert the quarter")) 
        user_coin_quarter = user_coin * 0.25
        user_coin_dime = float(input("please insert the dime"))
        user_coin_dime_tot = user_coin_dime * 0.10 
        user_coin_nickel = float(input("please insert the nickel"))
        user_coin_nickel_tot = user_coin_nickel * 0.05
        user_coin_penny = float(input("please insert the penny"))
        user_coin_penny_tot = user_coin_penny * 0.01
        total_coin = user_coin_quarter + user_coin_dime_tot + user_coin_nickel_tot + user_coin_penny_tot
        if total_coin >= MENU["espresso"]["cost"] :
            
            change = total_coin - MENU["espresso"]["cost"]
            print(f"here is your change {change} and here is your espresso")
            resources["water"] -= 50
            resources["coffee"] -= 18
        elif total_coin < MENU["espresso"]["cost"] :
            print("sorry that's not enough money. Money refunded.")
        elif total_coin == MENU["espresso"]["cost"] :
            print("thank you for the exact change and here is your espresso")
            resources["water"] -= 50
            resources["coffee"] -= 18

    else :
        print("sorry there is not enough resources to make your drink")
    

def latte_resources() :
    global resources 
    if resources["water"] >=200 and resources["milk"] >= 150 and resources["coffee"] >= 24 :
        print(f"the cost of  is {MENU["latte"]["cost"]}")
        print("please insert the coin")
        user_coin = float(input("please insert the quarter")) 
        user_coin_quarter = user_coin * 0.25
        user_coin_dime = float(input("please insert the dime"))
        user_coin_dime_tot = user_coin_dime  * 0.10 
        user_coin_nickel = float(input("please insert the nickel"))
        user_coin_nickel_tot = user_coin_nickel * 0.05
        user_coin_penny = float(input("please insert the penny"))
        user_coin_penny_tot = user_coin_penny * 0.01
        total_coin = user_coin_quarter + user_coin_dime_tot + user_coin_nickel_tot + user_coin_penny_tot
        if total_coin >= MENU["latte"]["cost"] :
            change = total_coin - MENU["latte"]["cost"]
            print(f"here is your change {change} and here is your latte")
            resources["water"] -= 200
            resources["milk"] -= 150
            resources["coffee"] -= 24
        elif total_coin < MENU["latte"]["cost"] :
            print("sorry that's not enough money. Money refunded.")
        elif total_coin == MENU["latte"]["cost"] :
            print("thank you for the exact change and here is your latte")
            resources["water"] -= 200
            resources["milk"] -= 150
            resources["coffee"] -= 24

    else :
        print("sorry there is not enough resources to make your drink")


def cappuccino_resources() :
    global resources 
    if resources["water"] >=250 and resources["milk"] >= 100 and resources["coffee"] >= 24 :
        print(f"the cost of  is {MENU["cappuccino"]["cost"]}")
        print("please insert the coin")
        user_coin = float(input("please insert the quarter")) 
        user_coin_quarter = user_coin * 0.25
        user_coin_dime = float(input("please insert the dime"))
        user_coin_dime_tot = user_coin_dime  * 0.10 
        user_coin_nickel = float(input("please insert the nickel"))
        user_coin_nickel_tot = user_coin_nickel * 0.05
        user_coin_penny = float(input("please insert the penny"))
        user_coin_penny_tot = user_coin_penny * 0.01
        total_coin = user_coin_quarter + user_coin_dime_tot + user_coin_nickel_tot + user_coin_penny_tot
        if total_coin >= MENU["cappuccino"]["cost"] :
            change = total_coin - MENU["cappuccino"]["cost"]
            print(f"here is your change {change} and here is your cappuccino")
            resources["water"] -= 250
            resources["milk"] -= 100
            resources["coffee"] -= 24
        elif total_coin < MENU["cappuccino"]["cost"] :
            print("sorry that's not enough money. Money refunded.")
        elif total_coin == MENU["cappuccino"]["cost"] :
            print("thank you for the exact change and here is your cappuccino")
            resources["water"] -= 250
            resources["milk"] -= 100
            resources["coffee"] -= 24

    else :
        print("sorry there is not enough resources to make your drink")



order()
order_again = input("would you like to order again ? type yes to make  or no for turning machine off : ").lower()
while order_again == "yes" :
    order()
    order_again = input("would you like to order again ? type yes or no : ").lower()
if order_again == "no" :
    print("thank you for your order have a nice day")

