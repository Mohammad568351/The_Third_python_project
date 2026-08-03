# import moduols
from random import randrange

# define the variables the starting money and the currency and when the user is losing
starting_money = 1000
current_money = starting_money
loss_limit = starting_money / 2

# ask the user what is the number of rounds need ??
number_of_rounds = int(input("Enter the number of rounds you want to play: "))

# define a variable this variable means what is the number of rounds played
number_of_rounds_played = 0

# looping about the rounds
for i in range(number_of_rounds):
    if current_money <= loss_limit:
        print(f"Game over — you've lost half your starting money ({loss_limit} gold remaining or less).")
        break

    while True:
        try:
            # define a variable and this variable means the remaining amount the user or a participate have
            bet_amount = int(input(f"You have {current_money} gold. How much do you want to bet? "))
            if bet_amount <= 0:
                print("Bet must be greater than zero. Try again.")
                continue
            if bet_amount > current_money:
                print("You can't bet more than your current balance. Try again.")
                continue
            break
        except:
            print("Please enter a valid whole number.")

    # this step for I can genrate the red and green balls and the percantage about these
    random_number = randrange(1,11)

    # the condition for I can determine according to number which the ball the green or the red ball
    if random_number in range(1,7):
        module_drawn = "Green ball"
    else:
        module_drawn = "Red ball"

    # other condition to gernrate according to the module_drawn the balance or the amount
    if module_drawn == "Green ball":
        current_money = current_money + bet_amount
        print(f"You drew GREEN! You won {bet_amount}. New balance: {current_money}")
    else:
        current_money = current_money - bet_amount
        print(f"You drew RED! You lost {bet_amount}. New balance: {current_money}")

    number_of_rounds_played += 1

# print the final result and the summary

print("=============== GAME OVER ===============")
print(f"Starting money: {starting_money}")
print(f"Final balance: {current_money}")

if current_money > starting_money:
    print(f"Result: You WON a total of {current_money - starting_money} gold!")
elif current_money < starting_money:
    print(f"Result: You LOST a total of {starting_money - current_money} gold.")
else:
    print("Result: You broke even.")