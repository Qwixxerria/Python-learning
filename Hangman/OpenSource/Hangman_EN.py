import sys
import random

print("Hi! Let's play hangman!")
print("You know what that is, right?")

ask = input("").lower()

def Hangman():
    print("Think of a word!")

    secret_word = input("Your word: ").lower()
    secret_word_length = len(secret_word)
    tries = random.randint(6, 10)
    true_tries = 0

    print("The word has been chosen!")

    while True:
        print("Number of tries:", tries)
        isit = input("Your guess: ").lower()

        word_length = len(isit)

        if word_length != 1:
            print("You can only guess one letter at a time!")
            continue

        if isit in secret_word:
            print("That letter is in the secret word!")
            print("")
            true_tries += 1

            if true_tries == secret_word_length:
                print("Victory! The secret word was:", secret_word)
                input("")
                sys.exit()

        if isit not in secret_word:
            print("That letter is not in the secret word")
            tries -= 1

            if tries <= 0:
                print("You're out of tries, the secret word was:", secret_word)
                input()
                sys.exit()

if ask == "yes" or ask == "yeah" or ask == "of course" or ask == "i know" or ask == "yes, i know" or ask == "yes i know":
    Hangman()

elif ask == "no" or ask == "nope" or ask == "i don't know" or ask == "no, i don't know" or ask == "no of course not" or ask == "no i don't know":

    print("Okay, here are the rules:")
    print("Hangman is a classic word game on paper (or online) for two or more players, where you have to guess a secret word letter by letter")
    print("Got it?")

    ask_pon = input("").lower()

    if ask_pon == "no" or ask_pon == "no i don't get it" or ask_pon == "no, i don't get it":
        print("Okay, I'll explain how to play step by step:")
        print("1. Choosing a word: the first player picks a word, and a gallows drawing is made next to it, but since we're in a console I'll just tell you the number of remaining tries")
        print("2. Guessing: the second player names one letter at a time. If they guess correctly, the number of tries stays the same; if they guess wrong, 1 try is lost")
        print("Tip: Start with common letters like o, e, a, i, t, n, s, r")
        print("")
        print("I hope everything is clear now, and if not, you'll figure it out as you play!")
        Hangman()

    elif ask_pon == "yes" or ask_pon == "yeah" or ask_pon == "of course" or ask_pon == "got it" or ask_pon == "yes, i got it" or ask_pon == "yes i got it":
        print("Great!")
        Hangman()