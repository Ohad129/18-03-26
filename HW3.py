import random

def casino():
    rate = [2, 3, 9, 7, 11]
    symbols = ["🍒", "🍋", "⭐", "🔔", "💎"]
    money = 50
    while True:
        print("=== SLOT MACHINE === \n")
        while True:
            bet = int(input(f"how much do u wanna bet?, you have {money}$ "))
            if money >= bet > 0:
             break
            print("enter valid amount")
        money -= bet
        slot1 = random.randint(0, 4)
        slot2 = random.randint(0, 4)
        slot3 = random.randint(0, 4)
        print("the slots are: ")
        print(symbols[slot1], symbols[slot2], symbols[slot3])
        if slot1 == slot2 == slot3:
            money += bet * 777 * rate[slot1]
            print("jackpot, you won:", bet * 777 * rate[slot1])
            print("you have now: ", money)
        elif slot1 == slot3 or slot1 == slot2:
            money += bet * rate[slot1]
            print("congratulations, you won:", bet * rate[slot1])
            print("you have now: ", money)
        elif slot2 == slot3:
            money += bet * rate[slot2]
            print("congratulations, you won:", bet * rate[slot2])
            print("you have now: ", money)
        else:
            print("you lost this round")
        if money == 0:
            print("you ran out of money, better luck next time")
            break
        keep_playing = input("do you want to keep playing? 1 for yes 0 for no ")
        if keep_playing == '0':
            break

casino()