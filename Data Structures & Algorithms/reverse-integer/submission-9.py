class Solution:
    def reverse(self, x: int) -> int:
        MAXIMUM = 2**31 - 1
        res = 0
        flag = False

        if x == - 2**31:
            return 0

        if x < 0:
            x *= -1
            flag = True

        while x:
            digit = x % 10
            x = x // 10

            if (MAXIMUM // 10 < res) or ( MAXIMUM // 10 == res and digit > MAXIMUM % 10):
                return 0

            res = res * 10 + digit

        return res if not flag else -res
