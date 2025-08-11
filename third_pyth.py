import random
choices = ["rock", "paper", "scissors"]

player_wins = 0
computer_wins = 0

print("Let's play rock, paper, or scissors")

while player_wins < 2 and computer_wins < 2:

    player_choice = input("Choose rock, paper, or scissors: ").lower()
    computer_choice = random.choice(choices)

    print(f"Computer choice: {computer_choice}")

    if (player_choice == "rock" and computer_choice == "scissors") or (player_choice == "scissors" and computer_choice == "paper") or (player_choice == "paper" and computer_choice == "rock"):
        winner = "Player"
        print(winner)

    elif (player_choice == "rock" and computer_choice == "rock") or (player_choice == "scissors" and computer_choice == "scissors") or (player_choice == "paper" and computer_choice == "paper"):
        winner = "Tie"
        print(winner)

    else:
        winner = "Computer"
        print(winner)

    if winner == "Player":
        player_wins += 1
        print("You won")
    elif winner == "Computer":
        computer_wins += 1
        print("Computer won")
    else:
        print("It's a tie")

    print(f"Current Score - Player: {player_wins}, Computer: {computer_wins}")

    if player_wins > computer_wins:
        print("Congratulations! You won.")
    else:
        print("Computer won!")