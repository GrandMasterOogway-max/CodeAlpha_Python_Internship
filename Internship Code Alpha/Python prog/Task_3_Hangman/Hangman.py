import random
# List of 5 predefined words
words = ["python", "laptop", "garden", "planet", "rocket"]

# Pick a random word
secret_word = random.choice(words)

# Game state
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Display starts as underscores
display = ["_"] * len(secret_word)

print("=== HANGMAN ===")
print("Guess the word one letter at a time.")
print(f"You are allowed {max_wrong} incorrect guesses.\n")

while wrong_guesses < max_wrong and "_" in display:
    print("Word:", " ".join(display))
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "none")
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

    guess = input("\nEnter a letter: ").lower().strip()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!\n")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

# Result
if "_" not in display:
    print("Word:", " ".join(display))
    print("Congratulations, you won!")
else:
    print("Game over! You ran out of guesses.")
    print("The word was:", secret_word)