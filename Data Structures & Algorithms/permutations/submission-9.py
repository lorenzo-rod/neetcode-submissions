class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        seen = set()
        permutation = []

        def dfs():

            if len(permutation) == len(nums):
                res.append(permutation[:])
                return
            
            for num in nums:
                if num not in seen:
                    seen.add(num)
                    permutation.append(num)
                    dfs()
                    permutation.pop()
                    seen.discard(num)

        dfs()

        return res
