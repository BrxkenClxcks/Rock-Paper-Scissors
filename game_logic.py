"""Game logic for the Rock, Paper, Scissors project."""

import random

choices = ("Rock", "Paper", "Scissors")


def get_choice():
    """Returns a random choice chosen by the computer."""
    return random.choice(choices)


def num_rounds(rounds):
    value = rounds.strip()

    if not value.isdigit():
        return None

    num_rounds_value = int(value)

    if num_rounds_value <= 0:
        return None

    return num_rounds_value


def decide_winner(play_choice, comp_choice):
    play_choice = play_choice.lower()
    comp_choice = comp_choice.lower()

    if play_choice == comp_choice:
        return "tie"

    if play_choice == "rock" and comp_choice == "scissors":
        return "player"
    if play_choice == "paper" and comp_choice == "rock":
        return "player"
    if play_choice == "scissors" and comp_choice == "paper":
        return "player"

    return "computer"


def round_message(play_choice, comp_choice, round_winner):
    if round_winner == "player":
        result = "You won this round!"
    elif round_winner == "computer":
        result = "You lost this round! Computer won :("
    else:
        result = "This round is a tie!"

    return (
        f"You chose: {play_choice}\n"
        f"Computer chose: {comp_choice}\n\n"
        f"{result}"
    )


def game_stats(play_score, comp_score):
    if play_score > comp_score:
        result = "You won the game! :)"
    elif play_score < comp_score:
        result = "You lost the game! :("
    else:
        result = "The game ended in a tie."

    return (
        f"Final score:\n"
        f"You: {play_score}\n"
        f"Computer: {comp_score}\n\n"
        f"{result}"
    )
