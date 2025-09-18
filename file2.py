import random

while True:
    user_action = input("enter a choice (rock,paper and scissers): ")
    possible_actions = ["rock","paper", "scissers"]
    computer_action = random.choice (possible_actions)
    print(f"\nyou chose {user_action}, computer chose {computer_action}.\n")


    if user_action == computer_action:
        print(f"both players selected {user_action}. its a tie!")
    elif user_action =="rock":
       
        if computer_action == "scissers":
           print("rock smashes scissers! you win!")
        else:
           print("scissers cuts paper! you lose")
    
    elif user_action =="paper":
        if computer_action == "rock":
           print("paper covers rock! you win!")
        else:
           print ("scissers cuts paper! you lose.")
   
    elif user_action =="scissers":
        if computer_action == "paper":
           print("scissers cuts paper! you win!")
        else:
           print("rock smashes scissers! you lose.")
    
    play_again = input("play again y/n")
    if play_again != "y":
       break