class Solution:
    def isHappy(self, n: int) -> bool:
        
        def sum_digits(n):

            res = 0

            while n:
                digit = n % 10
                n = n // 10
                res += digit**2
            
            return res
        
        slow = n
        fast = sum_digits(n)

        while slow != 1 and slow != fast:
            slow = sum_digits(slow)
            fast = sum_digits(sum_digits(fast))

        return slow == 1
