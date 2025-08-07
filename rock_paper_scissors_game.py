import random

options = ["scissors", "rock", "paper"]

while True:
    choice = input("choose any one rock/paper/scissors: ").lower()
    computer_choice = random.choice(options)
    print("computer choice: ",computer_choice)
    if choice=="rock" and computer_choice=="paper" or  choice=="paper" and computer_choice=="scissors" or choice=="scissors" and computer_choice=="rock":
        print("computer won!!!")
    elif choice == computer_choice:
        print("draw match!!")
    else:
        print("you won!!")

    print("==================================")

    ask_again=input("do you want to play again yes/no?").upper()
    if ask_again=="YES":
        continue
    else:
        print("thank you!!")
        break







