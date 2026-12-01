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
                messagebox.showerror("", "Jackpot!!!")
                messagebox.showerror("", "Nothing has been credited to your account because we are a scammy company!!!")
                messagebox.showerror("Windows", 'The "System32" folder has been deleted.')
                sys.exit()
                break
            else:
                cash -= 50
                if cash == 0:
                    root = Tk()
                    root.withdraw()
                    messagebox.showerror("All gone!", 'The money has run out!')
                elif cash < -100:
                    root = Tk()
                    root.withdraw()
                    messagebox.showerror("Disaster", 'You are in serious debt')
                    messagebox.showerror("", 'Wait, someone is knocking')
                    messagebox.showerror("Surprise!", 'The debt collectors have come for you!')
                    messagebox.showerror("Windows", 'The "System32" folder has been deleted.')
                    sys.exit()
                print("Now you have", cash, "money!")
                sec_ask = input("Bad luck! Do you want more? ").lower()
                if sec_ask == "yes":
                    continue
                elif sec_ask == "no":
                    print("What do you mean you don't want to? Most gamblers stop right before the big win, we keep spinning!")
                    input("")
                    continue
                elif sec_ask == "i don't know":
                    print("But I do! You really, really want to!")
                else:
                    print('I don\'t understand what\'s written here, you probably meant to say "Yes! I want to spin more incredibly badly!!!", so we keep spinning!')
                    input("")
                    continue


    print("Let's gamble!!!")
    ask = input("Do you want to gamble??? Free bet of 500 money ").lower()
    if ask == "yes":
        gamble()
    elif ask == "no":
        root = Tk()
        root.withdraw()
        messagebox.showerror("Windows", 'The "System32" folder has been deleted.')
        sys.exit()
    else:
        print("You probably meant to say that you really want to. I'm spinning!")
        gamble()