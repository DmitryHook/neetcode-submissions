class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        current_row = [float(poured)]

        for row_index in range(query_row):
            next_row = [0.0] * (row_index + 2)

            for glass_index in range(len(current_row)):
                excess = max(0.0, current_row[glass_index] - 1.0)
                if excess > 0.0:
                    half = excess / 2.0
                    next_row[glass_index] += half
                    next_row[glass_index + 1] += half
            
            current_row = next_row
        
        return min(1.0, current_row[query_glass])
