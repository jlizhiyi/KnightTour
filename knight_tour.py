class KnightTour:
    def __init__(self, n, start_x, start_y):
        """
        Initializes the KnightTour class with an n x n chessboard.
        inputs:
        * n - size of the chessboard (n x n)
        """
        self.n = n
        self.board = [[-1 for _ in range(n)] for _ in range(n)]
        self.moves = [
            (2, 1), (1, 2), (-1, 2), (-2, 1),
            (-2, -1), (-1, -2), (1, -2), (2, -1)
        ]
        self.start_x = start_x
        self.start_y = start_y
        self.board[self.start_x][self.start_y] = 0
    
    def is_valid_move(self, x, y) -> bool:
        """
        Returns True if the move to (x, y) is valid, meaning:
        * (x, y) is within the bounds of the board
        * (x, y) has not been visited yet (i.e., board[x][y] == -1)
        inputs:
        * x, y - coordinates to check
        returns:
        * True if valid, False otherwise
        """
        return 0 <= x < self.n and 0 <= y < self.n and self.board[x][y] == -1
    
    def get_degree(self, x, y) -> int:
        """
        Returns the number of valid moves available from position (x, y).
        inputs:
        * x, y - current position of the knight
        returns:
        * number of valid moves from (x, y)
        """
        degree = 0
        for dx, dy in self.moves:
            if self.is_valid_move(x + dx, y + dy):
                degree += 1
        return degree
    
    def solve(self) -> list:
        """
        Uses Warnsdorff's heuristic to find a knight's tour for a knight (chess)
        on an n x n chessboard.

        inputs:
        * n - size of the chessboard
        * x, y - current position of the knight
        * move_count - number of moves made so far

        returns:
        * list of tuples representing the knight's tour path if successful,
          otherwise None
        """
        # edge cases
        if self.n < 5:
            print(f"n = {self.n}; a knight's tour is not possible for n < 5.")
            return None
        
        # main logic
        path = [(self.start_x, self.start_y)]
        current_x, current_y = self.start_x, self.start_y

        for move_count in range(1, self.n * self.n):
            next_x, next_y = -1, -1
            min_degree = float('inf')

            for dx, dy in self.moves:
                new_x, new_y = current_x + dx, current_y + dy
                if self.is_valid_move(new_x, new_y):
                    degree = self.get_degree(new_x, new_y)
                    if degree < min_degree:
                        min_degree = degree
                        next_x, next_y = new_x, new_y
            
            if next_x == -1 or next_y == -1:
                print("No valid moves left; tour is not possible.")
                return None
            
            self.board[next_x][next_y] = move_count
            path.append((next_x, next_y))
            current_x, current_y = next_x, next_y
        
        return path