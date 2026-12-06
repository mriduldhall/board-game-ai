class ColumnsPolicy:
    @staticmethod
    def score(game, move):
        columns = len(game.board[0])
        middle = columns // 2
        distance = abs(move - middle)
        return abs(middle - distance)
