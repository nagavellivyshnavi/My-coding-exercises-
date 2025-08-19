MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 30
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 50
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 60
    }
}

resources = {
    "water": 1000,
    "milk": 500,
    "coffee": 200,
    "money": 0
}

def is_resource_sufficient(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] > resources.get(item, 0):
            print(f"Sorry, not enough {item}.")
            return False
    return True

def process_payment(cost):
    print(f"Please pay ₹{cost}")
    paid = int(input("Enter amount in ₹: "))
    if paid >= cost:
        change = paid - cost
        if change > 0:
            print(f"Here is ₹{change} in change.")
        resources["money"] += cost
        return True
    else:
        print("Sorry, that's not enough money. Payment refunded.")
        return False

def make_coffee(drink_name, ingredients):
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"Here is your {drink_name}. Enjoy!")

def report():
    print(f"\nWater: {resources['water']}ml")
    print(f"Milk: {resources.get('milk', 0)}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ₹{resources['money']}\n")

def coffee_machine():
    is_on = True
    while is_on:
        choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
        if choice == "off":
            is_on = False
        elif choice == "report":
            report()
        elif choice in MENU:
            drink = MENU[choice]
            if is_resource_sufficient(drink["ingredients"]):
                if process_payment(drink["cost"]):
                    make_coffee(choice, drink["ingredients"])
        else:
            print("Invalid choice. Please try again.")

coffee_machine()