class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        previous_group = 0
        current_group = 1
        result = 0

        for index in range(1, len(s)):
            if s[index] == s[index - 1]:
                current_group += 1
            else:
                result += min(previous_group, current_group)

                previous_group = current_group
                current_group = 1

        result += min(previous_group, current_group)

        return result
