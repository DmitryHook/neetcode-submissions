class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        frequency = {}
        first_index = {}
        last_index = {}

        for index, number in enumerate(nums):
            frequency[number] = frequency.get(number, 0) + 1

            if number not in first_index:
                first_index[number] = index

            last_index[number] = index

        degree = max(frequency.values())
        shortest_length = len(nums)

        for number in frequency:
            if frequency[number] == degree:
                length = last_index[number] - first_index[number] + 1
                shortest_length = min(shortest_length, length)

        return shortest_length

        
