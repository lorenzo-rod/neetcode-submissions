class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def pow(x, n):

            if n < 0:
                return pow(1 / x, -n)

            if n == 0:
                return 1
            
            remainder = n % 2
            n = n // 2

            res = pow(x, n)
            res *= res

            return x * res if remainder else res
        
        return pow(x, n)
