Rock, Paper, Scissors Game

Project Description:
This project is a Rock, Paper, Scissors game that I made using Python and Tkinter. The game lets the player choose how many rounds they want to play before starting. After the game starts, the player can pick Rock, Paper, or Scissors each round. The computer randomly chooses its move, and then the program decides who won that round.

The program keeps track of the current round, the total number of rounds, the player's score, and the computer's score. When all rounds are finished, the program shows the final score and tells the player if they won, lost, or tied the game.

I split the project into multiple files so the code is easier to read and better organized:

- main.py: starts the program and opens the game window
- gui.py: contains the Tkinter window, buttons, labels, and game screen
- game_logic.py: contains the main game logic, like choosing the computer move, checking the number of rounds, deciding the winner, and creating result messages

Setup Instructions:
1. Make sure Python is installed on the computer.
2. Download all of the project files.
3. Keep main.py, gui.py, and game_logic.py in the same folder.
4. Open the folder in IDLE, VS Code, or another Python editor.

Run Instructions:
Option 1 - Run with IDLE:
1. Open IDLE.
2. Click File, then Open.
3. Open main.py.
4. Click Run, then Run Module.
5. The Rock, Paper, Scissors game window should open.

Option 2 - Run with the terminal or command prompt:
1. Open the folder that has the project files.
2. Click in the folder path bar or open a terminal in that folder.
3. Type this command:

python main.py

If that does not work, try:

python3 main.py

The dependencies are:
- Python 3
- Tkinter
- random

Tkinter is used for the graphical user interface. The random module is used so the computer can randomly choose Rock, Paper, or Scissors. Random comes with Python automatically. Tkinter also comes with most Python installations, but on some computers it may need to be installed separately.

How to Play:
1. Enter the number of rounds you want to play.
2. Click Start Game.
3. Choose Rock, Paper, or Scissors.
4. The game will show what you picked, what the computer picked, and who won the round.
5. Keep playing until all rounds are finished.
6. The final result will show whether you won, lost, or tied.
7. Press Reset if you want to play again.


Demo Video Link:
https://uofnorthflorida-my.sharepoint.com/:v:/g/personal/n01542024_unf_edu/IQDeDKkhNl-UR4StGBJniftmASUqhslbgzF9x7uI2luyJ9g?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=agpqUK

Programming Concepts Used:
This project uses multiple programming concepts that we learned in class, including:

- Variables to store scores, rounds, and choices
- Functions to organize the game logic
- A class to create and manage the GUI
- If statements to decide the winner
- A tuple to store the choices Rock, Paper, and Scissors
- Input validation to make sure the number of rounds is valid
- Error handling with a message box if the player enters the wrong input
- Event-driven programming with Tkinter buttons
- Importing code from multiple files

Challenges:
One challenge I had was making sure the score and round number updated correctly after each round. Another challenge was creating the GUI and making sure all the buttons and labels updated correctly while the game was running. I also had to make sure the buttons were disabled before the game started and after the game ended so the user could not click them at the wrong time.

Future Improvements:
In the future, I could improve this project by adding more features. I could add a player name input, a match history section, or a scoreboard that saves results to a file. I could also improve the design of the window by adding colors and images. 
Overall, this project is a working Rock, Paper, Scissors game with a graphical interface. It lets the player choose the number of rounds, play against the computer, track the score, and see the final result. I also organized the project into multiple files to make the code cleaner and easier to understand.

AI Usage:
I used AI to help improve the appearance of my GUI and to give me ideas on how to make my application better. I used it for suggestions on layout, organization, and possible features.

