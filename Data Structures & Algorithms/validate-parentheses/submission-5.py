class Solution:
    def isValid(self, s: str) -> bool:
        key = {'}': '{', ')': '(', ']':'['}
        stack = []

        for par in s:
            if par not in key:
                stack.append(par)
            elif not stack:
                return False
            elif par in key and key[par] != stack.pop():
                return False

        return len(stack) == 0