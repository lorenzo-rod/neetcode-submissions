class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        m, n = len(board), len(board[0])
        visited = set()
        
        def dfs(i, j, count):
            if count == len(word):
                return True
            if not -1 < i < m:
                    return False    
            if not -1 < j < n:
                    return False
            if (i, j) in visited or board[i][j] != word[count]:
                return False
            
            visited.add((i, j))
            res = False

            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy
                res = dfs(n_i, n_j, count + 1)

                if res:
                    break
                
            visited.discard((i, j))

            return res
        
        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        return False
                