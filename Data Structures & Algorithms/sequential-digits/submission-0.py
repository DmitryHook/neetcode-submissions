class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        digits = "123456789"
        result = []

        for start in range(len(digits)):
            for end in range(start + 2, len(digits) + 1):
                num = int(digits[start:end])
                if low <= num <= high:
                    result.append(num)
        
        return sorted(result)
