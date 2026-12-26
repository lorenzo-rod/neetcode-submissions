class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def pow(x, n):

            if n < 0:
                return pow( 1 / x, -n)

            if n == 0:
                return 1
            
            remainder = n % 2
            n = n // 2
            res = pow(x, n)

            if remainder:
                return x * res**2
            else:
                return res**2

        return pow(x, n)
        