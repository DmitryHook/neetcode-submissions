class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()

        n = len(coins)

        prefix = [0] * (n + 1)

        for i in range(n):
            left, right, count = coins[i]
            prefix[i + 1] = prefix[i] + (right - left + 1) * count

        answer = 0
        right = 0

        for left in range(n):
            start = coins[left][0]
            end = start + k - 1

            while right < n and coins[right][1] <= end:
                right += 1

            total = prefix[right] - prefix[left]

            if right < n and coins[right][0] <= end:
                overlap = end - coins[right][0] + 1
                total += overlap * coins[right][2]

            answer = max(answer, total)

        right = n - 1

        for left in range(n - 1, -1, -1):
            end = coins[left][1]
            start = end - k + 1

            while right >= 0 and coins[right][0] >= start:
                right -= 1

            total = prefix[left + 1] - prefix[right + 1]

            if right >= 0 and coins[right][1] >= start:
                overlap = coins[right][1] - start + 1
                total += overlap * coins[right][2]

            answer = max(answer, total)

        return answer
