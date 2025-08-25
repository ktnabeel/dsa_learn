## Algoexpert Solution
# def nonAttackingQueens(n):
#     # Write your code here.
#     #Each index 
#     columnPlacement = [0] * n
#     return getNumNonAttackQPlacement(0, columnPlacement,n)

# def getNumNonAttackQPlacement(row, columnPlacements, boardSize):
#     if row ==  boardSize :
#         return 1

#     validPlacements = 0
#     for col in range(boardSize):
#         if isNonAttackingPlacement(row, col, columnPlacements):
#             columnPlacements[row] = col
#             validPlacements += getNumNonAttackQPlacement(row+1, columnPlacements, boardSize)
        
#     return validPlacements

# def isNonAttackingPlacement(row, col, columnPlacements):
#     for previousRow in range(row):
#         columnToCheck = columnPlacements[previousRow]
#         sameColumn = columnToCheck == col
#         onDiagonal = abs(columnToCheck - col) == row - previousRow
#         if sameColumn or onDiagonal:
#                 return False
#     return True
class Solution:
    def solveNQueen(self, n ):
        col = set()
        posDiag = set() # row + column
        negDiag = set () # row - column
        result = []
        board = [["-"] * n for i in range(n)]

        def backtrack(r):
            if r == n:
                copy =  ["".join(row) for row in board ]
                result.append(copy)
                return
            for c in range(n):
                if c in col or (r+c) in posDiag or (r-c) in negDiag:
                    continue;
                
                col.add(c)
                posDiag.add(r+c)
                negDiag.add(r-c)
                board[r][c] ="Q"

                backtrack(r+1)

                col.remove(c)
                posDiag.remove(r+c)
                negDiag.remove(r-c)
                board[r][c] ="-"
        backtrack(0)
        return result




sol = Solution()
print (sol.solveNQueen(4))
#print (nonAttackingQueens(4)):

