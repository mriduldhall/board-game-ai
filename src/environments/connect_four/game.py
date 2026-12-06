from enum import Enum
from interfaces.connect_four_renderer import ConnectFourRenderer

class Marker(Enum):
    X = 'X'
    O = 'O'
    EMPTY = ' '


class Game:
    max_possible_score = 1
    min_possible_score = -1

    def __init__(self):
        self.player_one = Marker.X
        self.player_two = Marker.O
        self.current_player = self.player_one
        self.board = [[Marker.EMPTY] * 7 for _ in range(6)]  # 6 rows, 7 columns
        self.renderer = ConnectFourRenderer()

    @staticmethod
    def chance_node_required():
        return False

    def get_legal_actions(self):
        return [position for position, marker in enumerate(self.board[0]) if marker is Marker.EMPTY]

    def apply_deterministic_move(self, position):
        return self.make_move(position)

    def make_move(self, position):
        if self.check_end():
            raise ValueError("Game has already ended. No more moves can be made.")

        if isinstance(position, bool) or not isinstance(position, (int, str)):
            raise ValueError("Invalid move. Column must be an integer.")

        try:
            position = int(position)
        except (ValueError, TypeError):
            raise ValueError("Invalid move. Column must be an integer.")

        if position not in self.get_legal_actions():
            raise ValueError("Invalid move. Column is either full or out of bounds.")

        placed = False
        row = len(self.board) - 1
        while not placed and row >= 0:
            if self.board[row][position] == Marker.EMPTY:
                self.board[row][position] = self.current_player
                placed = True
            row -= 1

        self.current_player = self.player_two if self.current_player is self.player_one else self.player_one
        return True

    def check_victory(self):
        coordinates = [[0, 3], [1, 3], [2, 3], [3, 3], [4, 3], [5, 3], [2, 0], [2, 1], [2, 2], [2, 4], [2, 5], [2, 6]]
        number_of_columns = len(self.board[0])
        number_of_rows = len(self.board)

        for coordinate in coordinates:
            row = coordinate[0]
            col = coordinate[1]
            if self.board[row][col] != Marker.EMPTY:
                marker = self.board[row][col].value

                # check horizontal
                if col + 3 < number_of_columns:
                    if self.board[row][col] == self.board[row][col + 1] == self.board[row][col + 2] == self.board[row][col + 3]:
                        return marker
                if col + 2 < number_of_columns and col - 1 >= 0:
                    if self.board[row][col - 1] == self.board[row][col] == self.board[row][col + 1] == self.board[row][col + 2]:
                        return marker
                if col + 1 < number_of_columns and col - 2 >= 0:
                    if self.board[row][col - 2] == self.board[row][col - 1] == self.board[row][col] == self.board[row][col + 1]:
                        return marker
                if col - 3 >= 0:
                    if self.board[row][col - 3] == self.board[row][col - 2] == self.board[row][col - 1] == self.board[row][col]:
                        return marker

                # check vertical
                if row + 3 < number_of_rows:
                    if self.board[row][col] == self.board[row + 1][col] == self.board[row + 2][col] == self.board[row + 3][col]:
                        return marker
                if row + 2 < number_of_rows and row - 1 >= 0:
                    if self.board[row - 1][col] == self.board[row][col] == self.board[row + 1][col] == self.board[row + 2][col]:
                        return marker
                if row + 1 < number_of_rows and row - 2 >= 0:
                    if self.board[row - 2][col] == self.board[row - 1][col] == self.board[row][col] == self.board[row + 1][col]:
                        return marker
                if row - 3 >= 0:
                    if self.board[row - 3][col] == self.board[row - 2][col] == self.board[row - 1][col] == self.board[row][col]:
                        return marker

                # check diagonal negative
                if col + 3 < number_of_columns and row + 3 < number_of_rows:
                    if self.board[row][col] == self.board[row + 1][col + 1] == self.board[row + 2][col + 2] == self.board[row + 3][col + 3]:
                        return marker
                if col + 2 < number_of_columns and col - 1 >= 0 and row + 2 < number_of_rows and row - 1 >= 0:
                    if self.board[row - 1][col - 1] == self.board[row][col] == self.board[row + 1][col + 1] == self.board[row + 2][col + 2]:
                        return marker
                if col + 1 < number_of_columns and col - 2 >= 0 and row + 1 < number_of_rows and row - 2 >= 0:
                    if self.board[row - 2][col - 2] == self.board[row - 1][col - 1] == self.board[row][col] == self.board[row + 1][col + 1]:
                        return marker
                if col - 3 >= 0 and row - 3 >= 0:
                    if self.board[row - 3][col - 3] == self.board[row - 2][col - 2] == self.board[row - 1][col - 1] == self.board[row][col]:
                        return marker

                # check diagonal positive
                if col + 3 < number_of_columns and row - 3 >= 0:
                    if self.board[row - 3][col + 3] == self.board[row - 2][col + 2] == self.board[row - 1][col + 1] == self.board[row][col]:
                        return marker
                if col + 2 < number_of_columns and col - 1 >= 0 and row + 1 < number_of_rows and row - 2 >= 0:
                    if self.board[row - 2][col + 2] == self.board[row - 1][col + 1] == self.board[row][col] == self.board[row + 1][col - 1]:
                        return marker
                if col + 1 < number_of_columns and col - 2 >= 0 and row + 2 < number_of_rows and row - 1 >= 0:
                    if self.board[row - 1][col + 1] == self.board[row][col] == self.board[row + 1][col - 1] == self.board[row + 2][col - 2]:
                        return marker
                if col - 3 >= 0 and row + 3 < number_of_rows:
                    if self.board[row][col] == self.board[row + 1][col - 1] == self.board[row + 2][col - 2] == self.board[row + 3][col - 3]:
                        return marker

        return None

    def check_end(self):
        if self.check_victory() is not None:
            return True
        if not self.get_legal_actions():
            return True
        return False

    def clone(self):
        cloned_game = Game()
        cloned_game.board = [row.copy() for row in self.board]
        cloned_game.player_one = self.player_one
        cloned_game.player_two = self.player_two
        cloned_game.current_player = self.current_player
        return cloned_game

    def display_game(self):
        return self.renderer.render(self.board)

    @staticmethod
    def get_config():
        return "connect_four"

    def __eq__(self, other: object):
        if not isinstance(other, Game):
            return False
        return self.board == other.board and self.current_player == other.current_player
