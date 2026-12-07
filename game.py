"""
Tic Tac Toe rules, with no graphics: the board is a list of 9 cells (0..8, row by row), each "", "X" or "O".
Keeping the rules apart from Tkinter makes them testable and reusable by any interface.
"""

import random

PLAYERS = ("X", "O")
# The 8 winning lines: 3 rows, 3 columns, 2 diagonals.
WIN_LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))


class Game:
    def __init__(self, first=None):
        self.reset(first)

    def reset(self, first=None):
        """Start a new game; `first` chooses who plays first, otherwise it is random."""
        self.board = [""] * 9
        self.current = first if first in PLAYERS else random.choice(PLAYERS)
        self.winner = None
        self.winning_line = ()

    @property
    def is_tie(self):
        return self.winner is None and all(self.board)

    @property
    def is_over(self):
        return self.winner is not None or self.is_tie

    def play(self, cell):
        """Put the current player's mark in `cell`. Returns False (and changes nothing) if the move is not allowed."""
        if self.is_over or not 0 <= cell < 9 or self.board[cell]:
            return False
        self.board[cell] = self.current
        for line in WIN_LINES:
            if all(self.board[i] == self.current for i in line):
                self.winner, self.winning_line = self.current, line
                return True
        if not self.is_tie:  # the turn passes only if the game goes on
            self.current = PLAYERS[1] if self.current == PLAYERS[0] else PLAYERS[0]
        return True
