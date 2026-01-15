import random

def login_register():
    print("-- Quiz Application Login --")
    users_choice = input("Do you want to (L)ogin or (R)egister? ").lower()
    username = input("Enter Username: ")
    password = input("Enter Password:")

    if users_choice == 'r':
        with open("users.txt", "a") as f:
            f.write(f"{username},{password}\n")
        print("Registration successful!")
        return username
    else:
        try:
            with open("users.txt", "r") as f:
                for line in f:
                    stored_user, stored_pass = line.strip().split(',')
                    if stored_user == username and stored_pass == password:
                        print("Login successful!")
                        return username
        except FileNotFoundError:
            print("No users registered yet.")

        print("Invalid login.")
        return None

def run_quiz(username):
    questions = []
    try:
        with open("questions.txt", "r") as f:
            for line in f:
                questions.append(line.strip().split(','))
    except FileNotFoundError:
        print("Error: questions.txt file not found.")
        return
    selected_questions = random.sample(questions, min(len(questions), 5))
    score = 0

    for q_data in selected_questions:
        question = q_data[0]
        correct = q_data[1]
        options = q_data[1:]
        random.shuffle(options)

        print(f"\n{question}")
        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")
        user_choice = input("Your answer: ")
        if user_choice == correct:
            print("Correct!")
            score = score + 1
        else:
            print(f"Wrong. The answer was: {correct}")
                
    with open("quiz_scores.txt", "a") as f:
        f.write(f"{username},{score}\n")
    print(f"\nFinal Score: {score}/5")

user = login_register()
if user:
    playing = True
    while playing:
        run_quiz(user)
        again = input("\nDo you want to play again? (y/n): ").lower()
        if again != 'y':
            playing = False
            print("Thanks for playing! See You Next Time!")