import sys
import random

print("Привет! Давай поиграем в виселицу!")
print("Ты ведь знаешь что это такое, верно?")

ask = input("").lower()

def Hangman():
    print("Загадывай слово!")

    word = input("").lower().strip()
    if word == "" or word == " ":
        print("Слово не может быть пустым")
        input()
        return

    secret_word = list(word)
    asked = []
    guessed = []

    tries = random.randint(6, 10)

    print("Слово загадано!")

    while True:
        guess = input("Твоя догадка: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Проверить можно только одну букву!")
            print()
            continue

        if guess in asked or guess in guessed:
            print("Эта буква уже проверена!")
            print()
            continue

        if guess in secret_word:
            guessed.append(guess)
            print("Эта буква есть в загаданном слове!")
            print()
        else:
            asked.append(guess)
            tries -= 1
            print("Этой буквы нет в загаданном слове")
            input()

        if set(secret_word) == set(guessed):
            print("Победа! Загаданным словом было:", word)
            input()
            sys.exit()

        if tries <= 0:
            print("Проигрыш! Загаданным словом было:", word)
            input()
            sys.exit()

if ask == "да" or ask == "ага" or ask == "конечно" or ask == "знаю" or ask == "да, знаю" or ask == "да знаю":
    Hangman()

elif ask == "нет" or ask == "не" or ask == "не знаю" or ask == "нет, не знаю" or ask == "нет конечно" or ask == "нет не знаю":

    print("Хорошо, тогда вот правила:")
    print("Виселица — это классическая словесная игра на бeмаге (или в онлайн-формате) для двух и более игроков, где нужно угадать загаданное слово по буквам")
    print("Понятно?")

    ask_pon = input("").lower()

    if ask_pon == "нет" or ask_pon == "нет не понял" or ask_pon == "нет, не понял":
        print("Хорошо, я объясню тебе как играть поэтапно:")
        print("1. Загадывание слова: первый игрок выбирает слово, а рядом рисуется схема виселицы, но поскольку мы в консоли я просто буду говорить тебе количество оставшихся попыток")
        print("2. Угадывание: второй игрок называет по одной букве. Если он угадал количество попыток остается прежним, если он не угадал, то уходит 1 попытка")
        print("Совет: Начинай с частых букв, таких как о, е, а, и, т, н, с, р")
        print("")
        print("Надеюсь, что теперь тебе все понятно, если нет, то разберешься по ходу игры!")
        Hangman()

    elif ask_pon == "да" or ask_pon == "ага" or ask_pon == "конечно" or ask_pon == "понял" or ask_pon == "да, понял" or ask_pon == "да понял":
        print("Хорошо!")
        Hangman()
