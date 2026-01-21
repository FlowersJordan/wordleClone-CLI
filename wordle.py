from wonderwords import RandomWord

GREEN = '\033[92m'
YELLOW = '\033[93m'
GRAY = '\033[90m'
RESET = '\033[0m'

def generate_word():
    r = RandomWord()
    word = r.word(word_min_length=5,word_max_length=5)
    return word.lower()

def game():
    word = generate_word()
    max_guess = 6
    guesses_used = 0
    won = False


    while guesses_used < max_guess and not won:
        guess = input("Guess a 5 Letter word: ").lower()

        if len(guess) != 5:
            print("Invalid input. Please enter a 5 Letter word")
            continue

        guesses_used += 1


        for i in range(5):
            if guess[i] == word[i]:
                print(f"{GREEN}{guess[i]}{RESET}", end="")
            elif guess[i] in word:
                print(f"{YELLOW}{guess[i]}{RESET}", end="")
            else:
                print(f"{GRAY}{guess[i]}{RESET}", end="")
        print()

        if guess == word:
            won = True
            print(f"You guessed the word in {guesses_used} guesses!")
            print(f"The word was {word}")
    if not won:
        print(f"{RESET}You Lost! The word was {word}")


game()





