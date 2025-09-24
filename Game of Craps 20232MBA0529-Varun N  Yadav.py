import random

def roll_dice():
    return random.randint(1, 6) + random.randint(1, 6)

def play_craps():
    tokens = 10  # Initial bonus tokens
    while tokens > 0:
        print(f"You have {tokens} tokens.")
        bet = int(input("Place your Pass Line bet: "))
        if bet > tokens:
            print("Insufficient tokens. Please bet within your available tokens.")
            continue
        tokens -= bet
        first_roll = roll_dice()
        print(f"You rolled a {first_roll}.")
        if first_roll in [7, 11]:
            print("You win!")
            tokens += bet * 2
        elif first_roll in [2, 3, 12]:
            print("You lose.")
        else:
            point = first_roll
            print(f"Point established at {point}. Rolling until {point} or 7 is rolled.")
            while True:
                roll = roll_dice()
                print(f"You rolled a {roll}.")
                if roll == point:
                    print("You win!")
                    tokens += bet * 2
                    break
                elif roll == 7:
                    print("You lose.")
                    break
    print("Game over. You have no more tokens.")

if __name__ == "__main__":
    play_craps()