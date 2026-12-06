class ConnectFourPotentialHeuristic:
    def __init__(self):
        self.base_score = 5
        self.opponent_multiplier = -1.25

    @staticmethod
    def form_windows(board):
        windows = []
        number_of_rows = len(board)
        number_of_columns = len(board[0])

        for row in range(number_of_rows):
            for col in range(number_of_columns - 3):
                window = [board[row][col + i] for i in range(4)]
                windows.append(window)

        for row in range(number_of_rows - 3):
            for col in range(number_of_columns):
                window = [board[row + i][col] for i in range(4)]
                windows.append(window)

        for row in range(number_of_rows - 3):
            for col in range(number_of_columns - 3):
                window = [board[row + i][col + i] for i in range(4)]
                windows.append(window)

        for row in range(3, number_of_rows):
            for col in range(number_of_columns - 3):
                window = [board[row - i][col + i] for i in range(4)]
                windows.append(window)

        return windows

    def calculate_score(self, window, max_player, min_player):
        score = 0

        max_count = window.count(max_player)
        min_count = window.count(min_player)

        if max_count > 0 and min_count > 0:
            return 0

        if max_count > 0:
            score += self.base_score ** max_count
        elif min_count > 0:
            score += self.opponent_multiplier * (self.base_score ** min_count)

        return score

    def evaluate(self, game, is_maximising):
        if is_maximising:
            max_player = game.current_player
            min_player = game.player_one if game.current_player is game.player_two else game.player_two
        else:
            max_player = game.player_one if game.current_player is game.player_two else game.player_two
            min_player = game.current_player

        score = 0
        windows = self.form_windows(game.board)
        for window in windows:
            score += self.calculate_score(window, max_player, min_player)

        return score / (1 + abs(score))
