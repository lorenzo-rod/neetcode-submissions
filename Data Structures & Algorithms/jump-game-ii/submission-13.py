class Solution:
    def jump(self, nums: List[int]) -> int:
        
        farthest = 0
        steps = 0
        n = len(nums)
        l, r = 0, 0

        while farthest < n - 1:
            
            r = farthest
            steps += 1

            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])

            l = r + 1
            r = farthest
        
        return steps
            