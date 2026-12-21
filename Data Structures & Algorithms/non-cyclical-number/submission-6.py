class Solution:
    def isHappy(self, n: int) -> bool:
        
        def sum_digits(n):

            res = 0

            while n:
                digit = n % 10
                n = n // 10
                res += digit**2
            
            return res
        
        visited = set()

        print(n)

        while n != 1:

            if n in visited:
                return False

            visited.add(n)

            n = sum_digits(n)
            print(n)

        return True
