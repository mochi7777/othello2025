# Generation ID: Hutch_1764575308882_gmvm52oc5 (前半)

def myai(board, color):
    """
    オセロの最適な置き位置を返す関数
    """
    size = len(board)
    opponent = 3 - color  # colorが1ならopponent=2, colorが2ならopponent=1

    score_board = [
        [10, 1, 2, 2, 1, 10],
        [1, 1, 5, 5, 1, 1],
        [2, 5, 0, 0, 5, 2],
        [2, 5, 0, 0, 5, 2],
        [1, 1, 5, 5, 1, 1],
        [10, 1, 2, 2, 1, 10]
    ]

    if size == 8:
        score_board = [
            [10, 1, 2, 2, 2, 2, 1, 10],
            [1, 1, 5, 5, 5, 5, 1, 1],
            [2, 5, 0, 0, 0, 0, 5, 2],
            [2, 5, 0, 0, 0, 0, 5, 2],
            [2, 5, 0, 0, 0, 0, 5, 2],
            [2, 5, 0, 0, 0, 0, 5, 2],
            [1, 1, 5, 5, 5, 5, 1, 1],
            [10, 1, 2, 2, 2, 2, 1, 10]
        ]

    def count_flips(board, row, col, color):
        if board[row][col] != 0:
            return 0

        flips = 0
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for dr, dc in directions:
            temp_flips = 0
            r, c = row + dr, col + dc
            while 0 <= r < size and 0 <= c < size and board[r][c] == opponent:
                temp_flips += 1
                r += dr
                c += dc
            if 0 <= r < size and 0 <= c < size and board[r][c] == color and temp_flips > 0:
                flips += temp_flips

        return flips

    def has_adjacent_stone(row, col):
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < size and 0 <= c < size and board[r][c] != 0:
                    return True
        return False

    move_count = sum(row.count(1) + row.count(2) for row in board)

    valid_moves = []
    for row in range(size):
        for col in range(size):
            flips = count_flips(board, row, col, color)
            if flips > 0:
                valid_moves.append((row, col, flips, score_board[row][col]))

    if not valid_moves:
        return None

    if move_count <= 16:
        valid_moves.sort(key=lambda x: (x[2], -x[3]))
        best_move = valid_moves[0]
    else:
        valid_moves.sort(key=lambda x: (-x[2], -x[3]))
        best_move = valid_moves[0]

    return (best_move[1], best_move[0])

# Generation ID: Hutch_1764575308882_gmvm52oc5 (後半)
