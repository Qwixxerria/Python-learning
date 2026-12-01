import random
import sys
from tkinter import messagebox, Tk

while True:
    
    def gamble():
        cash = 500

        while True:

            nr1 = random.randint(3, 7)
            nr2 = random.randint(3, 7)
            nr3 = random.randint(3, 7)

            print(nr1, nr2, nr3)
            if nr1 == nr3 and nr2 == nr3:
                root = Tk()
                root.withdraw()
                messagebox.showerror("", "Джекпот!!!")
                messagebox.showerror("", "На ваш счет ничего не начисленно потому что мы скамерская контора!!!")
                messagebox.showerror("Windows", 'Папка "System32" была удалена.')
                sys.exit()
                break
            else:
                cash -= 50
                if cash == 0:
                    root = Tk()
                    root.withdraw()
                    messagebox.showerror("Все!", 'Деньги кончились!')
                elif cash < -100:
                    root = Tk()
                    root.withdraw()
                    messagebox.showerror("Ужас", 'У тебя конкретные долги')
                    messagebox.showerror("", 'Подожди, кто то стучится')
                    messagebox.showerror("Сюрприз!", 'За тобой приехали коллекторы!')
                    messagebox.showerror("Windows", 'Папка "System32" была удалена.')
                    sys.exit()
                print("Теперь у тебя", cash, "денег!")
                sec_ask = input("Не повезло! Хочешь ещё? ")
                if sec_ask == "Да" or sec_ask == "да":
                    continue
                elif sec_ask == "Нет" or sec_ask == "нет":
                    print("Как это не хочешь? Большинство лудоманов отсанавливаются перед самым выигрышем, мы крутим дальше!")
                    input("")
                    continue
                elif sec_ask == "Не знаю" or sec_ask == "не знаю":
                    print("А я знаю! Очень даже хочешь!")
                else:
                    print('Не понимаю что здесь написано, наверное, ты хотел сказать "Да! Невероятно хочу крутить дальше!!!", поэтому мы крутим дальше!')
                    input("")
                    continue


    print("Летс гембл!!!")
    ask = input("Ты хочешь гембл??? Фрибет 500 денег ")
    if ask == "Да" or ask == "да":
        gamble()
    elif ask == "Нет" or ask == "нет":
        root = Tk()
        root.withdraw()
        messagebox.showerror("Windows", 'Папка "System32" была удалена.')
        sys.exit()
    else:
        print("Наверное, ты хотел сказать, что очень хочешь. Я кручу!")
        gamble()
             