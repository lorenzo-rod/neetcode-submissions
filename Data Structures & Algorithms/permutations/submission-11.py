class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        permutation = []
        seen = set()

        def backtrack():

            if len(permutation) == len(nums):
                res.append(permutation[:])
                return
            
            for i in range(len(nums)):

                if nums[i] not in seen:

                    permutation.append(nums[i])
                    seen.add(nums[i])
                    backtrack()
                    seen.remove(nums[i])
                    permutation.pop()
        
        backtrack()

        return res
