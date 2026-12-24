class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        res = [[]]
        subset = []
        n = len(nums)
        nums.sort()

        def dfs(i):

            if i == n:
                return
            
            subset.append(nums[i])
            res.append(subset[:])
            dfs(i+1)
            subset.pop()

            while i + 1 < n and nums[i] == nums[i+1]:
                i += 1

            dfs(i+1)

        dfs(0)
        return res
        