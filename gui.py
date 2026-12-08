"""Graphical user interface for the Rock, Paper, Scissors project."""

import tkinter as tk
from tkinter import messagebox, ttk

from game_logic import (
    choices,
    decide_winner,
    game_stats,
    get_choice,
    num_rounds,
    round_message,
)


class GameGUI:
    """Tkinter GUI for playing Rock, Paper, Scissors."""

    def __init__(self, root):
        self.root = root
        self.root.title("Rock, Paper, Scissors Game")
        self.root.geometry("800x800")
        self.root.minsize(500, 500)

        self.total_rounds = 0
        self.current_round = 0
        self.play_score = 0
        self.comp_score = 0

        self.status_var = tk.StringVar(value="Enter the number of rounds, then start.")
        self.round_var = tk.StringVar(value="Round: Not started")
        self.score_var = tk.StringVar(value="Score - You: 0 | Computer: 0")
        self.result_var = tk.StringVar(value="Your round results will appear here.")

        self.choice_buttons = []
        self.round_entry = None

        self._build_layout()

    def _build_layout(self):
        """Build and place all GUI widgets."""
        container = ttk.Frame(self.root, padding=20)
        container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            container,
            text="Rock, Paper, Scissors",
            font=("Arial", 20, "bold"),
        ).pack(pady=(0, 14))

        controls = ttk.Frame(container)
        controls.pack(fill=tk.X, pady=(0, 16))

        ttk.Label(
            controls,
            text="Rounds:",
            font=("Arial", 11),
        ).pack(side=tk.LEFT)

        self.round_entry = ttk.Entry(controls, width=10)
        self.round_entry.pack(side=tk.LEFT, padx=10)

        ttk.Button(
            controls,
            text="Start Game",
            command=self.start_game,
        ).pack(side=tk.LEFT)

        ttk.Label(
            container,
            textvariable=self.status_var,
            font=("Arial", 11),
        ).pack(pady=(0, 8))

        ttk.Label(
            container,
            textvariable=self.round_var,
            font=("Arial", 12, "bold"),
        ).pack(pady=4)

        ttk.Label(
            container,
            textvariable=self.score_var,
            font=("Arial", 12),
        ).pack(pady=4)

        button_frame = ttk.Frame(container)
        button_frame.pack(pady=18)

        for choice in choices:
            button = ttk.Button(
                button_frame,
                text=choice,
                width=12,
                state=tk.DISABLED,
                command=lambda selected=choice: self.play_round(selected),
            )
            button.pack(side=tk.LEFT, padx=8)
            self.choice_buttons.append(button)

        result_box = ttk.LabelFrame(container, text="Result", padding=16)
        result_box.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            result_box,
            textvariable=self.result_var,
            font=("Arial", 12),
            justify=tk.CENTER,
            wraplength=440,
        ).pack(expand=True)

        ttk.Button(
            container,
            text="Reset",
            command=self.reset_game,
        ).pack(pady=(16, 0))

    def start_game(self):
        """Start a new game after validating the round input."""
        round_count = num_rounds(self.round_entry.get())

        if round_count is None:
            messagebox.showerror(
                "Invalid number of rounds",
                "Enter a whole number greater than 0.",
            )
            return

        self.total_rounds = round_count
        self.current_round = 1
        self.play_score = 0
        self.comp_score = 0

        self.status_var.set("Game started. Select Rock, Paper, or Scissors.")
        self.round_var.set(f"Round: {self.current_round} of {self.total_rounds}")
        self.score_var.set("Score - You: 0 | Computer: 0")
        self.result_var.set("Select your move for this round.")

        for button in self.choice_buttons:
            button.config(state=tk.NORMAL)

    def play_round(self, play_choice):
        """Play one round using the player's selected choice."""
        if self.current_round == 0 or self.current_round > self.total_rounds:
            return

        comp_choice = get_choice()
        round_winner = decide_winner(play_choice, comp_choice)

        if round_winner == "player":
            self.play_score += 1
        elif round_winner == "computer":
            self.comp_score += 1

        self.score_var.set(
            f"Score - You: {self.play_score} | Computer: {self.comp_score}"
        )

        self.result_var.set(
            round_message(play_choice, comp_choice, round_winner)
        )

        if self.current_round >= self.total_rounds:
            self.finish_game()
            return

        self.current_round += 1
        self.round_var.set(f"Round: {self.current_round} of {self.total_rounds}")

    def finish_game(self):
        """End the game and show final results."""
        for button in self.choice_buttons:
            button.config(state=tk.DISABLED)

        self.status_var.set("Game over. Press Reset to play again.")
        self.round_var.set(f"Round: {self.total_rounds} of {self.total_rounds}")
        self.result_var.set(game_stats(self.play_score, self.comp_score))

    def reset_game(self):
        """Reset the game to its starting state."""
        self.total_rounds = 0
        self.current_round = 0
        self.play_score = 0
        self.comp_score = 0

        self.round_entry.delete(0, tk.END)
        self.status_var.set("Enter the number of rounds, then start.")
        self.round_var.set("Round: Not started")
        self.score_var.set("Score - You: 0 | Computer: 0")
        self.result_var.set("Your round results will appear here.")

        for button in self.choice_buttons:
            button.config(state=tk.DISABLED)
