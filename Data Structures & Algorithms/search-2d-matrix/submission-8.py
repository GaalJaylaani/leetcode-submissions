class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        top, bot = 0, rows - 1

        while top <= bot:
            m = (top + bot) // 2
            if matrix[m][0] > target:
                bot = m - 1
            elif matrix[m][-1] < target:
                top = m + 1
            else:
                break

        if not (top <= bot):
            return False
        row = (top + bot) // 2
        s, e = 0, cols - 1
        while s <= e:
            m = (s + e) // 2
            if matrix[row][m] > target:
                e = m - 1
            elif matrix[row][m] < target:
                s = m + 1
            else:
                return True
        return False