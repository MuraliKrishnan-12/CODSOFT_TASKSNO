
import random

print("===== ROCK PAPER SCISSORS GAME =====")

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:
    user = input("\nChoose rock, paper, or scissors: ").lower()

    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    print("Your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("It's a Tie!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":
        print("\n===== FINAL SCORE =====")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)
        print("Thanks for playing!")
        break
