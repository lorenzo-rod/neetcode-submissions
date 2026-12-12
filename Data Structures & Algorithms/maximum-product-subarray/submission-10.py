class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        min_prod = max_prod = 1
        res = nums[0]

        for num in nums:

            if max_prod == 0:
                max_prod = 1
            
            if min_prod == 0:
                min_prod = 1
            
            max_prod *= num
            min_prod *= num

            if max_prod < min_prod:
                min_prod, max_prod = max_prod, min_prod
            
            max_prod = max(max_prod, num)
            min_prod = min(min_prod, num)

            res = max(max_prod, res)
        
        return res