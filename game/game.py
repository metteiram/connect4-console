from game.board import Board


class Game:
    PLAYERS = (("Player 1", "X"), ("Player 2", "O"))

    def __init__(self):
        self.board = Board()
        self.current_player = 0

    def run(self) -> None:
        print("Connect 4 — Hotseat Mode")
        self.board.render()

        while True:
            name, symbol = self.PLAYERS[self.current_player]
            col = self._ask_column(name)

            move = self.board.drop_piece(col, symbol)
            if move is None:
                print("Invalid move. Try another column.")
                continue

            self.board.render()

            if self.board.check_winner(*move):
                print(f" {name} wins!")
                return

            if self.board.is_full():
                print("🤝 Draw! Board is full.")
                return

            self.current_player = (self.current_player + 1) % len(self.PLAYERS)

    def _ask_column(self, player_name: str) -> int:
        while True:
            try:
                return int(input(f"{player_name}, choose column: ").strip())
            except ValueError:
                print("Please enter a valid column number.")
