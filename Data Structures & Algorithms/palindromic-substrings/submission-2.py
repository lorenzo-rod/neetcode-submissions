class Solution:
    def countSubstrings(self, s: str) -> int:
        
        res = 0
        n = len(s)
        maxl, maxr = 0, 0

        for i in range(n):
            l, r = i, i

            while l > -1 and r < n and s[l] == s[r]:
                res += 1
                l, r = l - 1, r + 1
            
            l, r = i, i + 1

            while l > -1 and r < n and s[l] == s[r]:
                res += 1                
                l, r = l - 1, r + 1
        
        return res
        
            

            