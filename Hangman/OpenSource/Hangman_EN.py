import sys
import random

print("Hi! Let's play hangman!")
print("You know what that is, right?")

ask = input("").lower()

def Hangman():
    print("Think of a word!")

    word = input("").lower().strip()
    if word == "" or word == " ":
        print("The word cannot be empty")
        input()
        return

    secret_word = list(word)
    asked = []
    guessed = []

    tries = random.randint(6, 10)

    print("The word has been set!")

    while True:
        guess = input("Your guess: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("You can only guess one letter!")
            print()
            continue

        if guess in asked or guess in guessed:
            print("This letter has already been checked!")
            print()
            continue

        if guess in secret_word:
            guessed.append(guess)
            print("This letter is in the secret word!")
            print()
        else:
            asked.append(guess)
            tries -= 1
            print("This letter is not in the secret word")
            input()

        if set(secret_word) == set(guessed):
            print("Victory! The secret word was:", word)
            input()
            sys.exit()

        if tries <= 0:
            print("You lose! The secret word was:", word)
            input()
            sys.exit()

if ask == "yes" or ask == "yeah" or ask == "of course" or ask == "i know" or ask == "yes, i know" or ask == "yes i know":
    Hangman()

elif ask == "no" or ask == "not" or ask == "i don't know" or ask == "no, i don't know" or ask == "no of course not" or ask == "no i don't know":

    print("Okay, then here are the rules:")
    print("Hangman is a classic word game on paper (or in an online format) for two or more players, where you need to guess the secret word letter by letter")
    print("Got it?")

    ask_pon = input("").lower()

    if ask_pon == "no" or ask_pon == "no i don't get it" or ask_pon == "no, i don't get it":
        print("Okay, I'll explain how to play step by step:")
        print("1. Choosing a word: the first player picks a word, and a gallows drawing is made next to it, but since we're in the console I'll just tell you the number of remaining tries")
        print("2. Guessing: the second player names one letter at a time. If they guess correctly, the number of tries stays the same; if they guess wrong, 1 try is lost")
        print("Tip: Start with common letters like o, e, a, i, t, n, s, r")
        print("")
        print("I hope it's all clear now, and if not, you'll figure it out as you play!")
        Hangman()

    elif ask_pon == "yes" or ask_pon == "yeah" or ask_pon == "of course" or ask_pon == "got it" or ask_pon == "yes, got it" or ask_pon == "yes got it":
        print("Great!")
        Hangman()
