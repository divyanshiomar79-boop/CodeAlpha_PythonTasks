import random

# List of 5 predefined words - as per instructions
WORD_LIST = ["python", "java", "hangman", "coding", "computer"]

# Hangman visual stages for each incorrect guess
HANGMAN_STAGES = [
    """

       | |
       |
       |
       |
       |

    """,
    """

       | |
       | O
       |
       |
       |

    """,
    """

       | |
       | O
       | |
       |
       |

    """,
    """

       | |
       | O
       | /|
       |
       |

    """,
    """

       | |
       | O
       | /|\\
       |
       |

    """,
    """

       | |
       | O
       | /|\\
       | /
       |

    """,
    """

       | |
       | O
       | /|\\
       | / \\
       |

    GAME OVER!
    """
]

def play_hangman():
    print("=" * 35)
    print(" WELCOME TO HANGMAN")
    print("=" * 35)

    # Select a random word from the list
    secret_word = random.choice(WORD_LIST)
    word_letters = list(secret_word)

    # Display word with underscores
    display_word = ["_"] * len(secret_word)

    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6 # Limit as per instructions

    # Main game loop
    while incorrect_guesses < max_incorrect_guesses and "_" in display_word:
        print(HANGMAN_STAGES[incorrect_guesses])
        print("Word: ", " ".join(display_word))
        print("Guessed Letters: ", ", ".join(guessed_letters))
        print(f"Remaining Guesses: {max_incorrect_guesses - incorrect_guesses}")

        # Get user input
        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess)!= 1 or not guess.isalpha():
            print("Please enter a single valid alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You have already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        # Check if guess is correct
        if guess in word_letters:
            print("Correct Guess!")
            # Reveal all occurrences of the guessed letter
            for i in range(len(word_letters)):
                if word_letters[i] == guess:
                    display_word[i] = guess
        else:
            print("Wrong Guess!")
            incorrect_guesses += 1

    # End game result
    print(HANGMAN_STAGES[incorrect_guesses])
    if "_" not in display_word:
        print("Congratulations! You Won! 🎉")
        print(f"The word was: {secret_word}")
    else:
        print("You Lost! 😢")
        print(f"The correct word was: {secret_word}")

# Run the game
if __name__ == "__main__":
    play_hangman()
    
if __name__ == "__main__":
    while True:  # loop for playing again
        play_hangman()
        play_again = input("\nDo you want to play again? yes/no: ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break