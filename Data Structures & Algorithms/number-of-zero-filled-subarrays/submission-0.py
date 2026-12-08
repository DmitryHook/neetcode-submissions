class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        result = 0
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
                result += zero_count
            else:
                zero_count = 0

        return result
