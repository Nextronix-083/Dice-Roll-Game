import random


def roll_dice():
    """
    Generates a random dice value between 1 and 6.
    """
    return random.randint(1, 6)


def play_game():
    print("=" * 40)
    print("🎲 Welcome to the Dice Roll Game 🎲")
    print("=" * 40)

    while True:

        input("\nPress ENTER to roll the dice...")

        dice = roll_dice()

        print(f"\nYou rolled: {dice}")

        if dice == 6:
            print("🎉 Lucky! You rolled the highest number!")
        elif dice == 1:
            print("😢 Oops! You rolled the lowest number.")
        else:
            print("Nice roll!")

        play_again = input("\nRoll again? (y/n): ").lower()

        if play_again != 'y':
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    play_game()