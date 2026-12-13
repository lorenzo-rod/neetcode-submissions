from collections import defaultdict, deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        graph = defaultdict(set)
        wordList.append(beginWord)
        n = len(wordList)
        m = len(wordList[0])

        for i in range(n):
            for j in range(i+1, n):
                for k in range(m):

                    s = wordList[i][0:k] + "*" + wordList[i][k+1:]
                    t = wordList[j][0:k] + "*" + wordList[j][k+1:]

                    if s == t:
                        graph[wordList[i]].add(wordList[j])
                        graph[wordList[j]].add(wordList[i])
        
        q = deque([(beginWord, 1)])
        visited = set([beginWord])

        while q:
            word, distance = q.popleft()

            if word == endWord:
                return distance

            for nei in graph[word]:

                if nei in visited:
                    continue
                
                visited.add(nei)
                q.append((nei, distance + 1))
        
        return 0
        