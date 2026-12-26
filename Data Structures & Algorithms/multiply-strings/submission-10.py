class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        if num1 == "0" or num2 == "0":
            return "0"

        num1 = "".join(list(reversed(num1)))
        num2 = "".join(list(reversed(num2)))
        n1, n2 = len(num1), len(num2)
        n = n1 + n2
        res = [0] * n
        str_map = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        int_map = {str_map[i] : i for i in range(len(str_map))}

        for i in range(n1):
            for j in range(n2):
                res[i+j] += int_map[num1[i]] * int_map[num2[j]]

        carry = 0

        for i in range(n):

            res[i] += carry
            carry = res[i] // 10
            res[i] = str_map[res[i] % 10]

        res = list(reversed(res))
        start = 0

        while res[start] == "0":
            start += 1

        return "".join(res[start:])

