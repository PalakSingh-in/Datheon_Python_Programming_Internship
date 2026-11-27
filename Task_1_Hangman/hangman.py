
import random

# Load words from the text file
def load_words():
    try:
        with open("words.txt", "r") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha()
            ]

        if not words:
            print("No valid words found in words.txt!")
            return ["python", "computer", "programming"]

        return words

    except FileNotFoundError:
        print("Error: words.txt file not found!")
        return ["python", "computer", "programming"]


# ASCII Hangman stages
HANGMAN = [
    """
      +---+
      |   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
    =========
    """
]


# Main game function
def play_game():

    words = load_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("   WELCOME TO HANGMAN GAME")
    print("================================")

    while incorrect_guesses < max_attempts:

        print(HANGMAN[incorrect_guesses])

        # Display the hidden word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Incorrect attempts:",
              incorrect_guesses, "/", max_attempts)

        print("Guessed letters:",
              ", ".join(sorted(guessed_letters)) or "None")

        # Check victory
        if all(letter in guessed_letters
               for letter in secret_word):
            print("\nCongratulations! You guessed the word!")
            print("The word was:", secret_word)
            return

        guess = input("\nGuess a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        # Prevent duplicate guesses
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            incorrect_guesses += 1

    # Game over
    print(HANGMAN[incorrect_guesses])
    print("\nGAME OVER!")
    print("You have used all 6 attempts.")
    print("The correct word was:", secret_word)


# Main program
if __name__ == "__main__":

    while True:
        play_game()

        again = input("\nWould you like to play again? (yes/no): ")
        if again.strip().lower() not in ["yes", "y"]:
            print("\nThank you for playing Hangman!")
            break
