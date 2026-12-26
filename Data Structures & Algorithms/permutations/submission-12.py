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

                if nums[i] not in seen:
                    seen.add(nums[i])
                    permutation.append(nums[i])
                    backtrack()
                    permutation.pop()
                    seen.discard(nums[i])

        backtrack()
        return res
        