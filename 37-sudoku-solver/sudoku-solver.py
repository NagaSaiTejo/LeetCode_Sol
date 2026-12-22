class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows=[[False]*10 for _ in range(9)]
        cols=[[False]*10 for _ in range(9)]
        boxes=[[False]*10 for _ in range(9)]
        empty=[]
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    empty.append((r, c))
                else:
                    val = int(board[r][c])
                    rows[r][val] = True
                    cols[c][val] = True
                    boxes[(r//3)*3 + c//3][val] = True
        def backtrack(idx):
            if idx == len(empty): return True
            r, c = empty[idx]
            b_idx = (r//3)*3 + c//3
            for val in range(1, 10):
                if not rows[r][val] and not cols[c][val] and not boxes[b_idx][val]:
                    board[r][c] = str(val)
                    rows[r][val] = True
                    cols[c][val] = True
                    boxes[b_idx][val] = True
                    if backtrack(idx+1): return True
                    board[r][c] = '.'
                    rows[r][val] = False
                    cols[c][val] = False
                    boxes[b_idx][val] = False
            return False
        backtrack(0)