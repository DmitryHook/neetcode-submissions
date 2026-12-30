class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        morse_codes = [
            ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....",
            "..", ".---", "-.-", ".-..", "--", "-.", "---", ".--.",
            "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-",
            "-.--", "--.."
        ]

        unique_transformations = set()

        for word in words:
            transformation = ""

            for letter in word:
                transformation += morse_codes[ord(letter) - ord('a')]

            unique_transformations.add(transformation)

        return len(unique_transformations)
