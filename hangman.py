import random

# Step 1: Store words
words = ["python", "apple", "tiger", "hello", "train"]

# Step 2: Welcome message
print("=" * 40)
print("       WELCOME TO HANGMAN")
print("=" * 40)

# Step 3: Main game
while True:

    # Select random word
    secret_word = random.choice(words)

    # Store guessed letters
    guessed_letters = []

    # Set attempts
    max_attempts = 6
    wrong_guesses = 0

    # Step 4: Play the game
    while wrong_guesses < max_attempts:

        # Display word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Remaining attempts:", max_attempts - wrong_guesses)
        print("Guessed letters:", guessed_letters)

        # Check win
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You Won!")
            break

        # Get input
        try:
            guess = input("Guess a letter: ").lower().strip()

        except EOFError:
            print("\nInput unavailable. Run in an interactive terminal.")
            exit()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        # Check repeated letters
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        # Store guess
        guessed_letters.append(guess)

        # Check correct or wrong
        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            wrong_guesses += 1

    # Step 5: Display result
    if all(letter in guessed_letters for letter in secret_word):
        print("\nYou Won!")
        print("Correct word:", secret_word)

    else:
        print("\nGame Over!")
        print("Correct word:", secret_word)

    # Step 6: Play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if play_again != "yes":
        print("\nThank you for playing Hangman!")
        break
