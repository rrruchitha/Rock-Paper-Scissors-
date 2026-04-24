import random

options = ["rock", "paper", "scissors"]

def play_round(player_choice):
    computer_choice = random.choice(options)

    if player_choice == computer_choice:
        result = "draw"

    elif (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        result = "win"

    else:
        result = "lose"

    return {
        "player": player_choice,
        "computer": computer_choice,
        "result": result
    }