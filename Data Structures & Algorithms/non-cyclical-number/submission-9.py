class Solution:
    def isHappy(self, n: int) -> bool:
        
        def sum_idx(n):

            res = 0

            while n:
                digit = n % 10
                res += digit**2
                n = n // 10

            return res
        
        slow = n
        fast = sum_idx(n)

        while slow != fast:
            slow = sum_idx(slow)
            fast = sum_idx(sum_idx(fast))
        
        return 1 == slow
