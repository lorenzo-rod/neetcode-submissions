from collections import deque
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        int_map = {
            "0": 0,
            "1": 1,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
        }

        str_map = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

        n1 = 0

        for c in num1:
            n1 = n1 * 10 + int_map[c]

        n2 = 0

        for c in num2:
            n2 = n2 * 10 + int_map[c]

        n3 = n1 * n2
        
        res = deque()

        while n3:
            res.appendleft(str_map[n3 % 10])
            n3 = n3 // 10

        return "".join(list(res))
        