class Node:

    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:

    def __init__(self):
        self.root = Node()
    
    def addWord(self, word):
        node = self.root

        for c in word:
            if c not in node.children:
                node.children[c] = Node()
            node = node.children[c]

        node.is_end = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        m = len(board)
        n = len(board[0])
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        visited = set()

        trie = Trie()

        for word in words:
            trie.addWord(word)

        root = trie.root
        res = []

        def dfs(i, j, node, word):

            if not -1 < i < m:
                return

            if not -1 < j < n:
                return

            if (i, j) in visited:
                return

            c = board[i][j]

            if c not in node.children:
                return

            visited.add((i, j))
            word.append(c)

            if node.children[c].is_end:
                res.append("".join(word))
                node.children[c].is_end = False
            
            for dx, dy in directions:
                n_i, n_j = i + dx, j + dy
                dfs(n_i, n_j, node.children[c], word)
            
            word.pop()
            visited.discard((i, j))

        for i in range(m):
            for j in range(n):
                dfs(i, j, root, [])
                if len(res) == len(words):
                    break
            if len(res) == len(words):
                break
        
        return res

        