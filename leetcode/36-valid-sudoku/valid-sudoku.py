class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        # Check rows
        for i in board:
            if len(set(''.join(i).replace('.',''))) != len(list(''.join(i).replace('.',''))):
                return False

        bt = [[board[m][n] for m in range(9)] for n in range(9)]
        for i in bt:
            if len(set(''.join(i).replace('.',''))) != len(list(''.join(i).replace('.',''))):
                return False
        
        for i in range(3):
            for j in range(3):
                pairs = [(m, n) for n in range(i*3, (i+1)*3) for m in range(j*3, (j+1)*3)]
                boxes = [board[pair[0]][pair[1]] for pair in pairs]
                if len(set(''.join(boxes).replace('.',''))) != len(list(''.join(boxes).replace('.',''))):
                    return False
        return True
        