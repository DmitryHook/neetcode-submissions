class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack = [0]

        for char in s:
            if char == '(':
                stack.append(0)
            else:
                current_score = stack.pop()

                if current_score == 0:
                    stack[-1] += 1
                else:
                    stack[-1] += current_score * 2

        return stack[0]
