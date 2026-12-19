class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        total_sum = sum(nums)

        prefix = 0
        result = []

        for i in range(n):
            current = nums[i]

            left = current * i - prefix

            right = (total_sum - prefix - current) - current * (n - i - 1)

            result.append(left + right)

            prefix += current

        return result
