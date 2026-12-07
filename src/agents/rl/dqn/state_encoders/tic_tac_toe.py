from environments.tic_tac_toe.game import Marker

class TicTacToeStateEncoder:
    @staticmethod
    def encode(game):
        features = []
        for cell in game.board:
            if cell is game.current_player:
                features.append(1)
            elif cell is Marker.EMPTY:
                features.append(0)
            else:
                features.append(-1)
        return tuple(features)

    @staticmethod
    def get_config():
        return "tic_tac_toe-dqn-relative-current-player"
