from environments.connect_four.game import Marker

class ConnectFourStateEncoder:
    @staticmethod
    def encode(game):
        encoded_state = ""
        for row in game.board:
            for cell in row:
                if cell is game.current_player:
                    encoded_state += "1"
                elif cell is Marker.EMPTY:
                    encoded_state += "0"
                else:
                    encoded_state += "-1"
        return encoded_state

    @staticmethod
    def get_config():
        return "connect_four-relative-current-player"
