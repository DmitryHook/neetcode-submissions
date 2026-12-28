class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7

        stack = []
        result = 0

        for i in range(len(arr) + 1):
            while stack and (
                i == len(arr) or arr[stack[-1]] > arr[i]
            ):
                index = stack.pop()

                left = index - stack[-1] if stack else index + 1
                right = i - index

                result += arr[index] * left * right

            stack.append(i)

        return result % MOD
