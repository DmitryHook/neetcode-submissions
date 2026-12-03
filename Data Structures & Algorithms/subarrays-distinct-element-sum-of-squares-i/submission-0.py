class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        result = 0

        for i in range(len(nums)):
            unique = set()

            for j in range(i, len(nums)):
                unique.add(nums[j])

                distinct_count = len(unique)
                result += distinct_count ** 2

        return result
