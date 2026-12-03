class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        seen = set()
        permutation = []

        def dfs():

            if len(permutation) == len(nums):
                res.append(permutation[:])
                return
            
            for i in range(len(nums)):
                if nums[i] not in seen:
                    seen.add(nums[i])
                    permutation.append(nums[i])
                    print(permutation)
                    dfs()
                    permutation.pop()
                    seen.discard(nums[i])

        dfs()

        return res
