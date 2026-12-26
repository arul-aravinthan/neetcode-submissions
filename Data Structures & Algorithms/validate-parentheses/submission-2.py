class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in ['(', '{', '[']:
                stack.append(c)
            if c in [')', '}', ']']:
                if not stack:
                    return False
                last_char = stack.pop()
                pair = last_char + c
                if pair not in ['()', '{}', '[]']:
                    return False
        if stack:
            return False
        return True