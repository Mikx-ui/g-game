import random
import os

BALANCE_FILE = "balance.txt"
def load_balance():
    if os.path.exists(BALANCE_FILE):
        with open(BALANCE_FILE, "r") as f:
            try:
                return int(f.read().strip())
            except ValueError:
                return 10000
    else:
        return 10000

def save_balance(balance):
    with open(BALANCE_FILE, "w") as f:
        f.write(str(balance))

def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    return die1, die2, total

def play_game():
    balance = load_balance()
    print("Welcome to the Even/Odd Dice Betting Game!")
    print(f"Your starting balance: ${balance}")

    while balance > 0:
        print(f"\nYour current balance: ${balance}")
        guess = input("Guess 'even' or 'odd': ").strip().lower()

        if guess not in ["even", "odd"]:
            print("Invalid guess. Type 'even' or 'odd'.")
            continue

        try:
            bet = int(input("How much you dropping??: "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if bet <= 0:
            print("Positive numbers please.")
            continue
        if bet > balance:
            print("You can't bet more than you have brokie.")
            continue

        die1, die2, total = roll_dice()
        print(f"\nYou rolled {die1} and {die2}. Total = {total}")

        result = "even" if total % 2 == 0 else "odd"

        if guess == result:
            balance += bet
            print(f"Typeshitt! The total is {result}. You win ${bet}!")
        else:
            balance -= bet
            print(f"FAAH! The total is {result}. You lose ${bet}.")

        save_balance(balance)

        if balance <= 0:
            print("\n GAME OVER (Get yo paper up).")
            break

        play_again = input("Play another round? (y/n): ").strip().lower()
        if play_again != "y":
            print(f"\nYou leave the game with ${balance}. Balance saved to {BALANCE_FILE}.")
            break

play_game()