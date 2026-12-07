########################################################################################################################
# ATTENTION: this version is tuned for macOS. On macOS Tkinter ignores the background colour of a button, so the
# winning cells are highlighted by colouring their BORDER instead.
# More about the problem: https://stackoverflow.com/questions/72056706/tkinter-button-background-color-is-not-working-in-mac-os
########################################################################################################################

import tkinter as tk

from game import Game

WIN_COLOR, TIE_COLOR = "green", "purple"


class TicTacToeApp:
    def __init__(self, window):
        self.window = window
        self.game = Game()
        self.score = {"X": 0, "O": 0, "Ties": 0}
        window.title("Tic Tac Toe by Linari Luca")

        self.label = tk.Label(window, font=("Verdana", 40))
        self.label.pack(side="top")
        tk.Button(window, text="Restart", font=("Verdana", 20), command=self.new_game).pack(side="top")
        self.score_label = tk.Label(window, font=("Verdana", 20))
        self.score_label.pack(side="top")

        frame = tk.Frame(window)
        frame.pack()
        self.buttons = []
        for cell in range(9):
            button = tk.Button(frame, text="", font=("Verdana", 40), width=5, height=2,
                               command=lambda cell=cell: self.click(cell))  # cell=cell: each button keeps its own number
            button.grid(row=cell // 3, column=cell % 3)
            self.buttons.append(button)
        self.default_border = self.buttons[0].cget("highlightbackground")  # remember it to restore it on restart
        self.refresh()

    def click(self, cell):
        if self.game.play(cell):
            if self.game.winner:
                self.score[self.game.winner] += 1
            elif self.game.is_tie:
                self.score["Ties"] += 1
            self.refresh()

    def new_game(self):
        self.game.reset()
        self.refresh()

    def refresh(self):
        """Redraw everything from the state of the game."""
        game = self.game
        for cell, button in enumerate(self.buttons):
            color = WIN_COLOR if cell in game.winning_line else TIE_COLOR if game.is_tie else self.default_border
            button.config(text=game.board[cell], highlightbackground=color, highlightcolor=color, highlightthickness=2)
        if game.winner:
            self.label.config(text=f"{game.winner} wins")
        elif game.is_tie:
            self.label.config(text="Tie!")
        else:
            self.label.config(text=f"{game.current} turn")
        self.score_label.config(text=f"X: {self.score['X']}   O: {self.score['O']}   Ties: {self.score['Ties']}")


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()
