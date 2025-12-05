import random

# Step 1: Predefined list of 5 words
words = ["python", "intern", "coding", "program", "hangman"]

# Step 2: Choose a random word
secret_word = random.choice(words)

# Step 3: Initialize game variables
correct_guesses = []
wrong_guesses = []
max_attempts = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.")

# Step 4: Game loop
while True:
    # Display the current progress of the word
    display_word = ""
    for letter in secret_word:
        if letter in correct_guesses:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)

    # Check win condition
    if all(letter in correct_guesses for letter in secret_word):
        print("\n🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Check lose condition
    if len(wrong_guesses) >= max_attempts:
        print("\n❌ You lost! The word was:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single valid letter.")
        continue

    # Check if already guessed
    if guess in correct_guesses or guess in wrong_guesses:
        print("⚠ You already guessed that letter!")
        continue

    # Check guess correctness
    if guess in secret_word:
        print("✔ Correct guess!")
        correct_guesses.append(guess)
    else:
        print("❌ Wrong guess!")
        wrong_guesses.append(guess)
        print(f"Mistakes: {len(wrong_guesses)}/{max_attempts}")