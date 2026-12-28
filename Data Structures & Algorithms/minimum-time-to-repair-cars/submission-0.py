class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        left = 1
        right = min(ranks) * cars * cars

        while left < right:
            middle = (left + right) // 2

            repaired_cars = 0

            for rank in ranks:
                repaired_cars += int((middle / rank) ** 0.5)

                if repaired_cars >= cars:
                    break

            if repaired_cars >= cars:
                right = middle
            else:
                left = middle + 1

        return left
