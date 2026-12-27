from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(s) < len(t):
            return ""

        lmin, rmin = 0, len(s)
        l = 0

        t_counter = defaultdict(int)
        s_counter = defaultdict(int)

        for c in t:
            t_counter[c] += 1

        def equals(s_counter, t_counter):
            sol = True

            for c in t_counter:
                if sol and s_counter[c] < t_counter[c]:
                    sol = False
                    break

            return sol

        for r in range(len(s)):

            s_counter[s[r]] += 1

            while equals(s_counter, t_counter):

                if r - l < rmin - lmin:
                    lmin, rmin = l, r

                s_counter[s[l]] -= 1
                l += 1

        return s[lmin:rmin+1] if rmin != len(s) else ""
            