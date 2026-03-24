import random
import time
levels = {
    "easy": {"range": 50, "attempts": 10},
    "medium": {"range": 100, "attempts": 8},
    "hard": {"range": 150, "attempts": 7}
}
def get_hint(diff, higher=True):
    if diff > 50:
        return "Too low!" if higher else "Too high!"
    else:
        return "Low!" if higher else "High!"
def play_game():
    print("\n🎯 Welcome to Number Guessing Game!")
    while True:
        level = input("Choose difficulty (easy/medium/hard): ").lower()
        if level in levels:
            break
        else:
            print("Invalid choice! Try again.")

    max_num = levels[level]["range"]
    max_attempts = levels[level]["attempts"]
    number = random.randint(1, max_num)
    attempts = 0
    start_time = time.time()
    print(f"\nI have selected a number between 1 and {max_num}.")
    print(f"You have {max_attempts} attempts.\n")
    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("⚠️ Enter a valid number!")
            continue
        attempts += 1
        remaining = max_attempts - attempts
        diff = abs(number - guess)
        if guess < number:
            print(get_hint(diff, higher=True))
        elif guess > number:
            print(get_hint(diff, higher=False))
        else:
            time_taken = int(time.time() - start_time)
            score = (remaining + 1) * 10
            print(f"\n🎉 Correct!")
            print(f"Time taken: {time_taken} seconds")
            print(f"Score: {score}")
            return score
        print(f"Attempts left: {remaining}\n")
    print(f"\n💀 Game Over! The number was {number}")
    return 0
def main():
    total_score = 0
    while True:
        total_score += play_game()
        print(f"\nTotal Score: {total_score}")

        choice = input("\nPlay again? (yes/no): ").lower()
        if choice != "yes":
            print("Thanks for playing! 👋")
            break
if __name__ == "__main__":
    main()