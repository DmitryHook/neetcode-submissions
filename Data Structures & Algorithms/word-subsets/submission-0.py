class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        required = Counter()

        for word in words2:
            current = Counter(word)

            for char, count in current.items():
                required[char] = max(required[char], count)

        result = []

        for word in words1:
            current = Counter(word)

            for char, count in required.items():
                if current[char] < count:
                    break
            else:
                result.append(word)

        return result
