class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        n = len(s)
        maxl, maxr = 0, 0
        max_length = 0

        for i in range(n):
            l, r = i, i
            length = 0

            while l > -1 and r < n:
                if s[l] == s[r]:
                    length += 1
                    if length > max_length:
                        max_length = length
                        maxl, maxr = l, r
                else:
                    break
                    
                l -= 1
                r += 1
        
        for i in range(n):
            l, r = i, i + 1
            length = 1

            while l > -1 and r < n:

                if s[l] == s[r]:
                    length += 1
                    if length > max_length:
                        max_length = length
                        maxl, maxr = l, r
                else:
                    break
                    
                l -= 1
                r += 1
        
        return s[maxl:maxr+1]
