class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        columns = set()
        plus_diag = set()
        neg_diag = set()

        res = []
        combination = [-1] * n

        def backtrack(row):

            if row == n:
                res.append(combination[:])
                return
            
            for col in range(n):

                if col in columns:
                    continue
                
                if row + col in plus_diag:
                    continue
                
                if row - col in neg_diag:
                    continue
                
                combination[row] = col
                columns.add(col)
                plus_diag.add(row + col)
                neg_diag.add(row - col)
                backtrack(row + 1)
                columns.discard(col)
                plus_diag.discard(row + col)
                neg_diag.discard(row - col)
                combination[row] = -1
        
        backtrack(0)

        def build_res(res):

            res_str = []

            for comb in res:
                s_list = []
                for col in comb:
                    s = "." * col + "Q" + "." * (n - col - 1)
                    s_list.append(s)
                res_str.append(s_list[:])
            
            return res_str


        return build_res(res)


