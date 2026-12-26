class Solution:
    def isValid(self, s: str) -> bool:
        
        char_map = {')' : '(', ']' : '[', '}' : '{'}
        stack = []

        for c in s:

            if c not in char_map:
                stack.append(c)
            else:
                if not stack or char_map[c] != stack.pop():
                    return False

        return not stack
        