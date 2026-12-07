import unittest

from game import PLAYERS, WIN_LINES, Game


def play_moves(game, moves):
    for cell in moves:
        game.play(cell)


class GameTest(unittest.TestCase):
    def test_every_winning_line_wins_for_x(self):
        for line in WIN_LINES:
            game = Game(first="X")
            others = [c for c in range(9) if c not in line]
            moves = []
            for i in range(3):  # X plays the line, O plays elsewhere
                moves += [line[i], others[i]]
            play_moves(game, moves)
            self.assertEqual((game.winner, game.winning_line), ("X", line), line)

    def test_o_can_win_too(self):
        game = Game(first="X")
        play_moves(game, [0, 3, 1, 4, 8, 5])
        self.assertEqual(game.winner, "O")

    def test_tie(self):
        game = Game(first="X")
        play_moves(game, [0, 1, 2, 4, 3, 5, 7, 6, 8])
        self.assertTrue(game.is_tie)
        self.assertIsNone(game.winner)

    def test_last_move_that_wins_is_a_win_not_a_tie(self):
        game = Game(first="X")
        play_moves(game, [0, 1, 2, 3, 4, 5, 7, 6, 8])
        self.assertEqual(game.winner, "X")
        self.assertFalse(game.is_tie)

    def test_occupied_cell_and_moves_after_the_end_are_ignored(self):
        game = Game(first="X")
        self.assertTrue(game.play(0))
        self.assertFalse(game.play(0))
        self.assertEqual(game.current, "O")  # the refused move did not pass the turn
        play_moves(game, [3, 1, 4, 2])  # X wins on the top row
        board = list(game.board)
        self.assertFalse(game.play(8))
        self.assertEqual(game.board, board)

    def test_invalid_cells_are_refused(self):
        game = Game(first="X")
        self.assertFalse(game.play(-1))
        self.assertFalse(game.play(9))

    def test_reset(self):
        game = Game(first="X")
        play_moves(game, [0, 3, 1, 4, 2])
        game.reset("O")
        self.assertEqual((game.board, game.current, game.winner), ([""] * 9, "O", None))
        self.assertIn(Game().current, PLAYERS)


class AppTest(unittest.TestCase):
    """Drive the real window without showing it."""

    def setUp(self):
        import tkinter as tk
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display available")
        self.root.withdraw()
        from TicTacToe import TicTacToeApp
        self.app = TicTacToeApp(self.root)
        self.app.game.reset("X")
        self.app.refresh()

    def tearDown(self):
        self.root.destroy()

    def test_a_win_updates_label_cells_and_score(self):
        for cell in (0, 3, 1, 4, 2):
            self.app.buttons[cell].invoke()
        self.assertEqual(self.app.label.cget("text"), "X wins")
        self.assertEqual([self.app.buttons[c].cget("text") for c in (0, 1, 2)], ["X", "X", "X"])
        self.assertEqual(self.app.buttons[0].cget("highlightbackground"), "green")
        self.assertIn("X: 1", self.app.score_label.cget("text"))
        self.app.buttons[8].invoke()  # ignored: the game is over
        self.assertEqual(self.app.buttons[8].cget("text"), "")

    def test_restart_clears_the_board_and_colours(self):
        for cell in (0, 3, 1, 4, 2):
            self.app.buttons[cell].invoke()
        self.app.new_game()
        self.assertTrue(all(b.cget("text") == "" for b in self.app.buttons))
        self.assertEqual(self.app.buttons[0].cget("highlightbackground"), self.app.default_border)
        self.assertIn("X: 1", self.app.score_label.cget("text"))  # the score is kept


if __name__ == "__main__":
    unittest.main()
