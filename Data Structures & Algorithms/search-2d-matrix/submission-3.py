class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows, cols = len(matrix), len(matrix[0])

        i, j = 0, rows-1
        while i <= j:
            row = (i + j)//2
            if target > matrix[row][-1]:
                i = row + 1
            elif target < matrix[row][0]:
                j = row - 1
            else:
                break
        
        #if not (i <= j):
            #return False
        row = (i+j) // 2
        i, j = 0, cols-1
        while i <= j:
            middle = (i + j) // 2
            if target < matrix[row][middle]:
                j = middle - 1
            elif target > matrix[row][middle]:
                i = middle + 1
            else:
                return True
        return False
            
        