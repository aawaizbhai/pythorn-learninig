# rock paper scissors program
import random

options = ("rock", "paper", "scissors")
running = True
player_score = 0
computer_score = 0
ties = 0

while running:

    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ").lower()

    print(f"player: {player}")
    print(f"computer: {computer}")

    if player == computer:
        print("IT'S A TIE!")
        ties += 1
    elif player == "rock" and computer == "scissors":
        print("YOU WIN!")
        player_score += 1
    elif player == "paper" and computer == "rock":
        print("YOU WIN!")
        player_score += 1
    elif player == "scissors" and computer == "paper":
        print("YOU WIN!")
        player_score += 1
    else:
        print("YOU LOSE!")
        computer_score += 1

    print("--------- SCORE ---------")
    print(f"Player: {player_score}")
    print(f"Computer: {computer_score}")
    print(f"Ties: {ties}")
    print("-------------------------")
