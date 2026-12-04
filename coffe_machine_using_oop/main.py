from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_maker = CoffeeMaker()

money_machine = MoneyMachine()

menu = Menu()

is_on = True

while is_on == True:
    user = str(input("What would you like? (espresso/latte/cappuccino): "))
    if user == "off" :
        print("Turning off the coffee machine...")
        break
    elif user == "report" :
        coffee_maker.report()
        money_machine.report()
    elif user == "espresso" or user == "latte" or user == "cappuccino":
        drink = menu.find_drink(user)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            coffee_maker.make_coffee(drink)


