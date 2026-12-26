class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        if num1 == "0" or num2 == "0":
            return "0"
        
        n1, n2 = len(num1), len(num2)
        res = [0] * (n1 + n2)
        str_map = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        int_map = {str_map[i] : i for i in range(len(str_map))}

        for i, c1 in enumerate(reversed(num1)):
            for j, c2 in enumerate(reversed(num2)):
                res[n1 + n2 - 1 - i - j] += int_map[c1] * int_map[c2]

        carry = 0
        
        for i in reversed(range(n1 + n2)):

            res[i] += carry
            carry = res[i] // 10
            res[i] = str_map[res[i] % 10]

        start = 0
        while res[start] == "0":
            start += 1
        
        return "".join(res[start:])

