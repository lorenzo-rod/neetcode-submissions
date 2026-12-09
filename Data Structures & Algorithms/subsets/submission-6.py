class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = [[]]
        subset = []

        def backtrack(idx):

            for i in range(idx, len(nums)):

                subset.append(nums[i])
                res.append(subset[:])
                backtrack(i+1)
                subset.pop()
        
        backtrack(0)

        return res
