class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        def isPali(l, r):
            while l < r and s[l] == s[r]:
                l += 1
                r -= 1

            return l >= r
        
        res = []
        palindromes = []
        
        def backtrack(idx):

            if idx >= len(s):
                res.append(palindromes[:])
                return

            for i in range(idx, len(s)):
                if isPali(idx, i):
                    palindromes.append(s[idx:i+1])
                    backtrack(i+1)
                    palindromes.pop()

        backtrack(0)
        return res
            
