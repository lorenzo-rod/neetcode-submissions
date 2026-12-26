class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        n = len(nums)
        permutation = []
        seen = set()

        def backtrack():

            if len(permutation) == n:
                res.append(permutation[:])
                return
            
            for i in range(n):

                if i not in seen:
                    seen.add(i)
                    permutation.append(nums[i])
                    backtrack()
                    permutation.pop()
                    seen.discard(i)

        backtrack()
        return res
        