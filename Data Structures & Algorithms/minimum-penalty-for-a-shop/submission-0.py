class Solution:
    def bestClosingTime(self, customers: str) -> int:
        min_penalty = 0
        current_penalty = 0
        best_hour = 0

        for hour, status in enumerate(customers):
            if status == "Y":
                current_penalty -= 1
            else:
                current_penalty += 1
            
            if current_penalty < min_penalty:
                min_penalty = current_penalty
                best_hour = hour + 1
        
        return best_hour
