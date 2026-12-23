class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        last_index = {}

        for i, c in enumerate(s):
            last_index[c] = i
        
        res = []
        i = 0
        last_appended = -1

        while i < len(s):

            last = last_index[s[i]]
            j = i

            while j < last and last_index[s[j]] <= last_index[s[i]]:
                j += 1
            
            if j == last:
                res.append(last - last_appended)
                i = last + 1
                last_appended = last
            else:
                i = j

        return res
