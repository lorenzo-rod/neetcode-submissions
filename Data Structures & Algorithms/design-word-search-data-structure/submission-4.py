class Node:

    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        node = self.root

        for c in word:
            if c not in node.children:
                node.children[c] = Node()
            node = node.children[c]
        
        node.is_end = True
        

    def search(self, word: str) -> bool:
        return self.search_trie(word, self.root)
    
    def search_trie(self, word, root):
        node = root
        for i, c in enumerate(word):
            if c == ".":
                for child in node.children.values():
                    if self.search_trie(word[i+1:], child):
                        return True
            if c not in node.children:
                return False
            node = node.children[c]
        
        return node.is_end

