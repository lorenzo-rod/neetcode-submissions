from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        t_counter = defaultdict(int)
        s_counter = defaultdict(int)

        for c in t:
            t_counter[c] += 1

        have = 0
        need = len(t_counter)

        lmin, rmin = 0, len(s)
        l, r = 0, 0

        for r in range(len(s)):
            c = s[r]
            s_counter[c] += 1

            if c in t_counter and s_counter[c] == t_counter[c]:
                have += 1
                
                while have == need:
                    if r - l < rmin - lmin:
                        lmin, rmin = l, r
                    
                    c = s[l]
                    s_counter[c] -= 1
                    l += 1

                    if s_counter[c] != t_counter[c] and s_counter[c] + 1 == t_counter[c]:
                        have -= 1
        
        return s[lmin:rmin + 1] if rmin != len(s) else ""
