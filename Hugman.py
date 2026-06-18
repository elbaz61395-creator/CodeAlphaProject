import random

def play_hangman():
    words_list = ["python", "software", "science", "matrix", "network"]
    secret_word = random.choice(words_list)
    guessed_letters = []
    max_attempts = 6
    wrong_attempts = 0

    print("--- Welcome to Hangman Game ---")
    print(f"Guess the word! You have {max_attempts} wrong attempts allowed.")

    while wrong_attempts < max_attempts:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord: " + display_word.strip())
        
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word correctly! 🎉")
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            wrong_attempts += 1
            remaining = max_attempts - wrong_attempts
            print(f"Wrong guess! '{guess}' is not in the word.")
            print(f"Attempts remaining: {remaining}")

    if wrong_attempts == max_attempts:
        print("\n💥 Game Over! You've run out of attempts.")
        print(f"The correct word was: '{secret_word}'")

if __name__ == "__main__":
    play_hangman()