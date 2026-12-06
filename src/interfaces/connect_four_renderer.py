import os


class ConnectFourRenderer:
    RESET = "\033[0m"
    MARKER_COLOURS = {"X": "\033[91m", "O": "\033[93m"}

    def __init__(self):
        self.use_colour = "NO_COLOR" not in os.environ

    def render(self, board):
        """Return a terminal-ready board from rows ordered top to bottom.

        Cells use X, O or a space, as strings or enum values.
        """
        columns = len(board[0])
        labels = " ".join(f"{column:^3}" for column in range(1, columns + 1))
        border = "+" + "+".join(["---"] * columns) + "+"
        lines = [f" {labels}".rstrip(), border]

        for row in board:
            cells = " | ".join(self._render_marker(marker) for marker in row)
            lines.append(f"| {cells} |")

        player_one = self._render_marker("X")
        player_two = self._render_marker("O")
        lines.extend((border, f"Player 1 ({player_one})    Player 2 ({player_two})"))
        return "\n".join(lines)

    def _render_marker(self, marker):
        symbol = getattr(marker, "value", marker)
        if symbol == " ":
            return "."

        colour = self.MARKER_COLOURS[symbol]
        if self.use_colour:
            return f"{colour}{symbol}{self.RESET}"
        return symbol
