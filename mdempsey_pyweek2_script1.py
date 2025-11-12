import random

# Generate a secret number between 1 and 50
secret_number = random.randint(1, 50)
attempts = 0
max_attempts = 7
game_won = False

print("🎮 Welcome to the Number Guessing Game! 🎮")
print(f"I'm thinking of a number between 1 and 50.")
print(f"You have {max_attempts} attempts to guess it!\n")

# Main game loop
while attempts < max_attempts and not game_won:
    # Get user input
    guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
    attempts += 1

    # Check if guess is equal to secret number
    if guess == secret_number:
        game_won = True
        print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")

    # Check if guess is less than secret number
    elif guess < secret_number:
        remaining = max_attempts - attempts

        # Check how far off the guess is
        if secret_number - guess > 10:
            print("📉 Too low! You're quite far off.")
        else:
            print("📉 Too low! But you're getting close!")

        # Boolean operator: and
        if remaining > 0 and remaining <= 2:
            print(f"⚠️  Only {remaining} attempt(s) left!")
        elif remaining > 0:
            print(f"💭 {remaining} attempts remaining.")

    # Check if guess is greater than secret number
    elif guess > secret_number:
        remaining = max_attempts - attempts

        # Check how far off the guess is
        if guess - secret_number > 10:
            print("📈 Too high! You're quite far off.")
        else:
            print("📈 Too high! But you're getting close!")

        # Boolean operator: or
        if remaining == 1 or remaining == 0:
            print(f"⚠️  Only {remaining} attempt(s) left!")
        elif remaining > 0:
            print(f"💭 {remaining} attempts remaining.")

    print()

# Check final game state using boolean operators
if not game_won and attempts >= max_attempts:
    print(f"😢 Game Over! The secret number was {secret_number}.")
    print("Better luck next time!")
elif game_won and attempts <= 3:
    print("🏆 Amazing! You're a guessing master!")
elif game_won:
    print("👍 Well done!")