from collections import defaultdict, deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        graph = defaultdict(set)
        wordList.append(beginWord)
        n = len(wordList)
        m = len(wordList[0])

        for i in range(n):
            for j in range(i+1, n):

                s, t = wordList[i], wordList[j]

                for k in range(m):

                    s1, t1 = s[0:k] + "*" + s[k+1:], t[0:k] + "*" + t[k+1:]

                    if s1 == t1:
                        graph[s].add(t)
                        graph[t].add(s)
        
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
        