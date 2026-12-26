from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        char_map = defaultdict(int)
        l, r = 0, 0
        res = 0

        for r in range(len(s)):

            char_map[s[r]] += 1
            maximum_count = max(char_map.values())
            distance = r - l + 1

            while distance - maximum_count > k:
                char_map[s[l]] -= 1
                l += 1
                maximum_count = max(char_map.values())
                distance = r - l + 1
            
            res = max(res, distance)
        
        return res

