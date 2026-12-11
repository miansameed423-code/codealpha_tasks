import random

# A small list of words for the game
words = ["python", "computer", "program", "keyboard", "student"]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the word one letter at a time.")
print("You can make up to 6 incorrect guesses.\n")

while wrong_guesses < max_wrong_guesses:
    # Show guessed letters and hide the remaining letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)

    # Check whether the player has guessed the whole word
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!\n")
    else:
        wrong_guesses += 1
        print("Sorry, that letter is not in the word.\n")

else:
    print("Game over! The word was:", secret_word)

print("\nThanks for playing!")
