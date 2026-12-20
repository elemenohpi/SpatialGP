import random

class TicTacToe:
    """
    Two-player Tic-Tac-Toe environment


    Supports difficulty:
      0 = easy
      1 = medium
      2 = hard
    """

    def __init__(self, difficulty: int = 1):
        self.board = [[0 for _ in range(3)] for _ in range(3)]
        self.done = False
        self.winner = 0
        self.steps = 0
        self.gamma = 0.95
        self.difficulty = difficulty

    def reset(self):
        self.board = [[0 for _ in range(3)] for _ in range(3)]
        self.done = False
        self.winner = 0
        self.steps = 0
        return self.get_obs(), self.done, 0

    def get_obs(self):
        return [c for row in self.board for c in row]

    def step(self, action):
        if self.done:
            return self.get_obs(), True, 0

        # agent move
        if not self.make_move(action, 1):
            self.done = True
            self.winner = -1
            return self.get_obs(), True, -1.0

        self.steps += 1


        reward = 0.1
        reward += 0.02 * sum(c == 1 for row in self.board for c in row)

        if self.check_winner(1):
            self.done = True
            self.winner = 1
            return self.get_obs(), True, +10.0 * (self.gamma ** self.steps)

        self.opponent_move()

        # opponent wins
        if self.check_winner(-1):
            self.done = True
            self.winner = -1
            return self.get_obs(), True, -10.0

        # draw
        if all(c != 0 for row in self.board for c in row):
            self.done = True
            self.winner = 0
            return self.get_obs(), True, +2.0 * (self.gamma ** self.steps)

        return self.get_obs(), False, reward


    def opponent_move(self):
        if self.difficulty == 0:
            self._opp_dumb()
        elif self.difficulty == 1:
            self._opp_medium()
        else:
            self._opp_smart()

    def _opp_dumb(self):
        for i in range(9):
            if self.make_move(i, -1):
                return

    def _opp_medium(self):

        if self.board[1][1] == 0:
            self.make_move(4, -1)
            return

        for i in [0, 2, 6, 8]:
            if self.make_move(i, -1):
                return

        self._opp_dumb()

    def _opp_smart(self):

        move = self.find_winning_move(-1)
        if move is not None:
            self.make_move(move, -1)
            return

        move = self.find_winning_move(1)
        if move is not None:
            self.make_move(move, -1)
            return

        if self.board[1][1] == 0:
            self.make_move(4, -1)
            return

        for i in [0, 2, 6, 8]:
            if self.make_move(i, -1):
                return

        self._opp_dumb()

    # ---------------------------------------------------------
    # helpers
    # ---------------------------------------------------------
    def make_move(self, pos, player):
        if pos < 0 or pos > 8:
            return False
        r, c = divmod(pos, 3)
        if self.board[r][c] != 0:
            return False
        self.board[r][c] = player
        return True

    def find_winning_move(self, player):
        for i in range(9):
            r, c = divmod(i, 3)
            if self.board[r][c] == 0:
                self.board[r][c] = player
                if self.check_winner(player):
                    self.board[r][c] = 0
                    return i
                self.board[r][c] = 0
        return None

    def check_winner(self, player):
        b = self.board
        for i in range(3):
            if all(b[i][j] == player for j in range(3)): return True
            if all(b[j][i] == player for j in range(3)): return True
        if all(b[i][i] == player for i in range(3)): return True
        if all(b[i][2 - i] == player for i in range(3)): return True
        return False

    def show_board(self):
        sym = {1: "X", -1: "O", 0: " "}
        print("\n".join([" | ".join(sym[c] for c in row) for row in self.board]))
        print("-" * 9)
