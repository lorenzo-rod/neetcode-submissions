class Solution:
    def checkValidString(self, s: str) -> bool:
        
        maximum, minimum = 0, 0

        for c in s:

            if c == '(':
                maximum, minimum = maximum + 1, minimum + 1
            elif c == ')':
                maximum, minimum = maximum - 1, minimum - 1
            else:
                maximum, minimum = maximum + 1, minimum - 1

            if maximum < 0:
                return False
            
            minimum = max(minimum, 0)

        return minimum == 0
