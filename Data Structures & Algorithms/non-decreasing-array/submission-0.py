class Solution:
    def checkPossibility(self, nums: List[int]) -> bool:
        changes = 0

        for index in range(len(nums) - 1):
            if nums[index] > nums[index + 1]:
                changes += 1

                if changes > 1:
                    return False

                if index == 0 or nums[index - 1] <= nums[index + 1]:
                    nums[index] = nums[index + 1]
                else:
                    nums[index + 1] = nums[index]

        return True
