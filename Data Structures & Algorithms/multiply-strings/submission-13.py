class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        
        m, n = len(num1), len(num2)
        res = [0] * (m + n)

        str_map = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        int_map = {c : i for i, c in enumerate(str_map)}

        for i in reversed(range(m)):
            for j in reversed(range(n)):
                res[i+j+1] += int_map[num1[i]] * int_map[num2[j]]
        
        carry = 0

        for i in reversed(range(m + n)):
            res[i] += carry
            carry = res[i] // 10
            res[i] = res[i] % 10
            res[i] = str_map[res[i]]
        
        start = 0
        while res[start] == "0":
            start += 1

        return "".join(res[start:])
