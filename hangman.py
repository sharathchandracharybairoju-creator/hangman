import random

# List of predefined words
words = ["python", "apple", "banana", "computer", "student"]

# Choose a random word
word = random.choice(words)

# Create blanks
guessed_word = ["_"] * len(word)

# Variables
wrong_guesses = 0
max_wrong = 6
guessed_letters = []

print("===================================")
print("      WELCOME TO HANGMAN GAME")
print("===================================")

while wrong_guesses < max_wrong and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", " ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    # Check valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated letter
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter is in word
    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Final Result
print("\n==============================")

if "_" not in guessed_word:
    print("Congratulations! You won!")
    print("The word was:", word)
else:
    print("Game Over!")
    print("The correct word was:", word)

print("==============================")