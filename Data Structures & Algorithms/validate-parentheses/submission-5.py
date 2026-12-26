class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opened = ['(', '{', '[']
        closed = [')', '}', ']']
        pairs =  ['()', '{}', '[]']
        for c in s:
            if c in opened:
                stack.append(c)
            if c in closed:
                if not stack:
                    return False
                last_char = stack.pop()
                pair = last_char + c
                if pair not in pairs:
                    return False
        return len(stack) == 0