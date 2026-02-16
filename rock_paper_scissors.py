import random

choices = ["stone", "paper", "scissors"]

user_score = 0
computer_score = 0

while user_score < 3 and computer_score < 3:
    print("\n--- New Round ---")
    user = input("Enter stone, paper, or scissors: ").lower()
    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a draw!")

    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        print("You win this round! 🎉")
        user_score += 1

    elif user in choices:
        print("Computer wins this round! 😎")
        computer_score += 1

    else:
        print("Invalid input!")

    print("Score -> You:", user_score, "| Computer:", computer_score)

print("\n===== GAME OVER =====")

if user_score == 3:
    print("🏆 Congratulations! You won the game!")
else:
    print("💻 Computer won the game!")

print("Final Score -> You:", user_score, "| Computer:", computer_score)