class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_index = {}
        res = []

        for i, c in enumerate(s):
            last_index[c] = i

        start = end = 0

        for i in range(len(s)):

            end = max(end, last_index[s[i]])

            if i == end:
                res.append(end - start + 1)
                start = end + 1
        
        return res
        