class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        left = min(nums)
        right = max(nums)

        while left < right:
            capability = (left + right) // 2

            houses = 0
            index = 0

            while index < len(nums):
                if nums[index] <= capability:
                    houses += 1
                    index += 2
                else:
                    index += 1

            if houses >= k:
                right = capability
            else:
                left = capability + 1

        return left
