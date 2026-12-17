class Solution:
    def containsDuplicate(self, row: List[str]) -> bool:
        prev = set()
        for item in row:
            if item == ".":
                continue
            if item in prev:
                return True
            prev.add(item)
        return False
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        columns = []
        column = []
        block1 = []
        block2 = []
        block3 = []
        for i in range(len(board)):
            if self.containsDuplicate(board[i]):
                return False
            block1 += board[i][0:3]
            block2 += board[i][3:6]
            block3 += board[i][6:9]
            if ((i + 1) % 3) == 0:
                if self.containsDuplicate(block1):
                    return False
                if self.containsDuplicate(block2):
                    return False
                if self.containsDuplicate(block3):
                    return False
                block1 = []
                block2 = []
                block3 = []
            for j in range(len(board)):
                column.append(board[j][i])
                if j == 8:
                    if self.containsDuplicate(column):
                        return False
                    column = []
        return True
        


                
                


        