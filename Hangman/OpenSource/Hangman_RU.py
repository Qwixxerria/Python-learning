import sys
import random

print("Привет! Давай поиграем в виселицу!")
print("Ты ведь знаешь что это такое, верно?")

ask = input("").lower()

def Hangman():
    print("Загадывай слово!")

    secret_word = input("Твое слово: ").lower() 
    secret_word_lenght = len(secret_word)
    tries = random.randint(6, 10)
    true_tries = 0

    print("Слово загадано!")

    while True:
        print("Количество попыток:", tries)
        isit = input("Твоя догадка: ").lower()

        word_lenght = len(isit)

        if word_lenght != 1:
            print("Можно проверить только одну букву!")
            continue

        if isit in secret_word:
            print("Эта буква есть в загаданном слове!")
            print("")
            true_tries += 1

            if true_tries == secret_word_lenght:
                print("Победа! Вот загаданное слово:", secret_word)
                input("")
                sys.exit()
            
        if isit not in secret_word:
            print("Этой буквы нет в загаданном слове")
            tries -= 1

            if tries <= 0:
                print("Попытки закончились, загаданным словом было:", secret_word)
                input()
                sys.exit()

if ask == "да" or ask == "ага" or ask == "конечно" or ask == "знаю" or ask == "да, знаю" or ask == "да знаю":
    Hangman()

elif ask == "нет" or ask == "не" or ask == "не знаю" or ask == "нет, не знаю" or ask == "нет конечно" or ask == "нет не знаю":

    print("Хорошо, тогда вот правила:")
    print("Виселица — это классическая словесная игра на бумаге (или в онлайн-формате) для двух и более игроков, где нужно угадать загаданное слово по буквам")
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