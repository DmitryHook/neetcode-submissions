class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:
        left = 1
        right = max(nums)

        while left < right:
            middle = (left + right) // 2

            operations = 0

            for balls in nums:
                operations += (balls - 1) // middle

            if operations > maxOperations:
                left = middle + 1
            else:
                right = middle

        return left
