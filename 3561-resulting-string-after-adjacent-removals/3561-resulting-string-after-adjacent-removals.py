class Solution(object):
    def resultingString(self, s):
        stack = []

        for ch in s:
            if stack:
                top = stack[-1]

                if (abs(ord(top) - ord(ch)) == 1 or
                    (top == 'a' and ch == 'z') or
                    (top == 'z' and ch == 'a')):
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)

        return "".join(stack)