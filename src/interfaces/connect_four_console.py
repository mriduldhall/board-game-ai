class ConnectFourInputHandler:
    def __init__(self, game):
        self.game = game

    def get_input(self):
        while True:
            try:
                column = int(input("Player " + self.game.current_player.value + ", please enter your column number: "))
                return column
            except (ValueError, TypeError):
                print("Invalid input. Please enter valid integers.")

    def get_move(self):
        while True:
            column = self.get_input()
            move = column - 1
            legal_moves = self.game.get_legal_actions()
            if move in legal_moves:
                return move
            else:
                print("Invalid move. Please try again.")
