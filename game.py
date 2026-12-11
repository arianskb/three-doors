import random
import webbrowser
import time

overleefde_rondes = 0
max_rondes = 100
ronde = 1
spel_actief = True
leven = 0

while spel_actief and ronde <= max_rondes:
    user_input = input("make a choice 1, 2, of 3: ")

    if user_input == "1":
        kans_dood = 0.33
    elif user_input == "2":
        kans_dood = 0.33
    elif user_input == "3":
        kans_dood = 0.33
    else:
        print("this door does not exist")
        kans_dood = None

    if kans_dood is not None:
        if random.random() < kans_dood:
            if leven < 1:
                print("you died noob")
                spel_actief = False
            else:
                leven -= 1
                print(f"you used a life! Lives remaining: {leven}")
        else:
            overleefde_rondes += 1

            if overleefde_rondes > 0 && overleefde_rondes % 5 == 0:
                leven += 1
                print(f"extra life earned! Lives: {leven}")

            print(f"you survived round {ronde}!")

        ronde += 1

    if not spel_actief:
        print(f"GAME OVER, you made it to round: {ronde - 1}")
        time.sleep(3)
        webbrowser.open("https://youtu.be/CQeezCdF4mk?si=bj9XAh8CBE0uN6tr")

    if spel_actief and ronde > max_rondes:
        print(f"SIKE, YOU MADE IT TO: {max_rondes}, WINNER!!!")
        time.sleep(3)
        webbrowser.open("https://youtu.be/Aq5WXmQQooo?si=Cs-M-oZfZBP8U8Vb")
