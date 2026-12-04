class Solution:
    def maxProduct(self, s: str) -> int:
        length = len(s)
        palindrome_lengths = [0] * (1 << length)

        for mask in range(1, 1 << length):
            subsequence = []

            for index in range(length):
                if mask & (1 << index):
                    subsequence.append(s[index])

            if subsequence == subsequence[::-1]:
                palindrome_lengths[mask] = len(subsequence)

        max_product = 0

        for first_mask in range(1, 1 << length):
            if palindrome_lengths[first_mask] == 0:
                continue

            for second_mask in range(first_mask + 1, 1 << length):
                if palindrome_lengths[second_mask] == 0:
                    continue

                if first_mask & second_mask == 0:
                    product = (
                        palindrome_lengths[first_mask]
                        * palindrome_lengths[second_mask]
                    )
                    max_product = max(max_product, product)

        return max_product
