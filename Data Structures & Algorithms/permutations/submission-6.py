class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        seen = set()
        permutation = []

        def dfs(idx):

            if idx == len(nums):
                res.append(permutation[:])
                return
            
            for i in range(len(nums)):
                if nums[i] not in seen:
                    seen.add(nums[i])
                    permutation.append(nums[i])
                    dfs(idx+1)
                    permutation.pop()
                    seen.discard(nums[i])

        dfs(0)

        return res
