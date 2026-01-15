import random
from datetime import datetime
username = input("Please enter your username:")
print(f"Welcome: {username}!")

user_score = 0
CPU_score = 0
options = ["rock","paper","scissors"]

while user_score < 10 and CPU_score < 10:
    print(f"\n-- Score | {username}: {user_score} | CPU: {CPU_score} --")
    user_choice = input("Choose rock, paper or scissors:").lower()

    if user_choice not in options:
        print("Wrong option, please try again!")
        continue
    cpu_choice = random.choice(options)
    if user_choice == cpu_choice:
        print("Its a tie!")
    elif (user_choice == "rock" and cpu_choice == "scissors") or \
    (user_choice == "paper" and cpu_choice == "rock") or \
    (user_choice == "scissors" and cpu_choice == "paper"):
        print("You Win!")
        user_score = user_score + 1
    else:
        print("You Lose!")
        CPU_score = CPU_score + 1

print("\nGame Over!")
with open ("scores.txt", "a") as file:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"{username},{now},{user_score},{CPU_score}\n")

print(f"Final results saved for {username}.")
