class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # first check if rows are valid

        for row in range(9):
            check = set()
            for col in range(9):
                if board[row][col] == ".":
                        continue
                if board[row][col] in check:
                    return False
                check.add(board[row][col])

        for col in range(9):
            check = set()
            for row in range(9):
                if board[row][col] == ".":
                        continue
                if board[row][col] in check:
                    return False
                check.add(board[row][col])

        # Check each box. 
        # 0, 4 (1) = 0, 0 (0).  0, 4-1
        # 4, 4 (1) = 1, 1 (1)  1/3 * 3 + 1 = 1 1

        for box in range(9):
            check = set()
            for row in range(3):
                for col in range(3):
                    i = (box//3) * 3 + row
                    j = (box%3) * 3 + col
                    if board[i][j] == ".":
                        continue
                    if board[i][j] in check:
                        return False
                    check.add(board[i][j])
        return True
        
        