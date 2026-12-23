class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # helper for checking valid list
        def isValidList(x: List[str]) -> bool:
            # make copy
            copy = x[:]

            # remove blanks
            while "." in copy:
                copy.remove(".")
            
            # valid digits
            for digit in copy:
                if digit not in "123456789":
                    return False
            
            # if there are duplicates in the list
            if len(list(set(copy))) < len(copy):
                return False
            
            # valid
            return True
            
        # check rows
        for row in board:
            if not isValidList(row):
                return False

        # check columns
        for i in range(9):
            # create list for each column first
            columnList = []
            for row in board:
                columnList.append(row[i])
            if not isValidList(columnList):
                return False

        # check sub-boxes
        for w in [0,3,6]:
            for x in [0,3,6]:
                subBoxList = []
                for y in range(w, w + 3):
                    for z in range(x, x + 3):
                        subBoxList.append(board[y][z])
                if not isValidList(subBoxList):
                    return False
        
        return True
                


