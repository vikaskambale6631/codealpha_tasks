import random

def hangman():
    # List of gessing words 
    words = ["apple", "tiger", "python", "robot", "cloud"]
    
    # Randomly choose one words
    word = random.choice(words)
    guessed = ["_"] * len(word)  # display blanks for each letter
    attempts_left = 6
    guessed_letters = []

    print(" Welcome to Hangman!")
    print("You have 6 incorrect guesses. Good luck!")
    print(" ".join(guessed))

    # ittrate loop 
    while attempts_left > 0 and "_" in guessed:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print(" Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print(" You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f" Good job! '{guess}' is in the word.")
            # Reveal guessed letters
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            attempts_left -= 1
            print(f" Sorry, '{guess}' is not in the word. Attempts left: {attempts_left}")

        print(" ".join(guessed))

    # End of game
    if "_" not in guessed:
        print("\n 🤩🤩Congratulations! You guessed the word:", word)
    else:
        print("\n Game Over! The word was:", word)

# Run the game
if __name__ == "__main__":
    hangman()
 