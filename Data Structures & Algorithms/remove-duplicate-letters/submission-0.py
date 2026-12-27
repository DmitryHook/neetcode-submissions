class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last_occurrence = {}

        for index, char in enumerate(s):
            last_occurrence[char] = index

        stack = []
        seen = set()

        for index, char in enumerate(s):

            if char in seen:
                continue

            while stack and char < stack[-1] and last_occurrence[stack[-1]] > index:
                removed_char = stack.pop()
                seen.remove(removed_char)

            stack.append(char)
            seen.add(char)

        return ''.join(stack)
