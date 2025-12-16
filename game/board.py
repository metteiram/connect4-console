from typing import List, Optional, Tuple


class Board:
    EMPTY = "."

    def __init__(self, rows: int = 6, cols: int = 7, win_length: int = 4):
        self.rows = rows
        self.cols = cols
        self.win_length = win_length
        self.grid: List[List[str]] = [
            [self.EMPTY for _ in range(cols)] for _ in range(rows)
        ]

    def drop_piece(self, col: int, symbol: str) -> Optional[Tuple[int, int]]:
        if not 0 <= col < self.cols:
            return None

        for row in reversed(range(self.rows)):
            if self.grid[row][col] == self.EMPTY:
                self.grid[row][col] = symbol
                return row, col
        return None

    def is_full(self) -> bool:
        return all(self.grid[0][c] != self.EMPTY for c in range(self.cols))

    def check_winner(self, row: int, col: int) -> bool:
        symbol = self.grid[row][col]
        directions = (
            (0, 1),   # horizontal
            (1, 0),   # vertical
            (1, 1),   # diagonal \
            (1, -1),  # diagonal /
        )

        for dr, dc in directions:
            if self._count_line(row, col, dr, dc, symbol) >= self.win_length:
                return True
        return False

    def _count_line(
        self, row: int, col: int, dr: int, dc: int, symbol: str
    ) -> int:
        count = 1
        count += self._count_direction(row, col, dr, dc, symbol)
        count += self._count_direction(row, col, -dr, -dc, symbol)
        return count

    def _count_direction(
        self, row: int, col: int, dr: int, dc: int, symbol: str
    ) -> int:
        r, c = row + dr, col + dc
        count = 0
        while 0 <= r < self.rows and 0 <= c < self.cols:
            if self.grid[r][c] != symbol:
                break
            count += 1
            r += dr
            c += dc
        return count

    def render(self) -> None:
        print()
        for row in self.grid:
            print(" ".join(row))
        print(" ".join(map(str, range(self.cols))))
        print()
