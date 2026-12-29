class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n == 1:
            return 0

        middle = 2 ** (n - 2)

        if k <= middle:
            return self.kthGrammar(n - 1, k)

        return 1 - self.kthGrammar(n - 1, k - middle)
