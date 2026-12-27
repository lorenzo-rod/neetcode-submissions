class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        res = 0
        l, r = 1, n - 2
        maxl, maxr = height[l-1], height[r+1]

        while l <= r:

            if maxl < maxr:
                res += max(0, maxl - height[l])
                maxl = max(maxl, height[l])
                l += 1
            else:
                res += max(0, maxr - height[r])
                maxr = max(maxr, height[r])
                r -= 1

        return res
        