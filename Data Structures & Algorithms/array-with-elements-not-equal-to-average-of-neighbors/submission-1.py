class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        nums.sort()

        middle = (len(nums) + 1) // 2

        small = nums[:middle]
        large = nums[middle:]

        result = []

        for i in range(len(large)):
            result.append(small[i])
            result.append(large[i])

        if len(small) > len(large):
            result.append(small[-1])

        return result
