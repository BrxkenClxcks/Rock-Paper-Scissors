"""Main launcher file for the Rock, Paper, Scissors project."""

import tkinter as tk

from gui import GameGUI


def main():
    """Create the game window and start the Tkinter event loop."""
    root = tk.Tk()
    GameGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
