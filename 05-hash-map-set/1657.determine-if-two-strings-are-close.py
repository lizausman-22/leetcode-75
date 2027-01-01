class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        if set(word1) != set(word2):
            return False

        frequency1 = {}
        frequency2 = {}

        for char in word1:
            if char in frequency1:
                frequency1[char] += 1
            else:
                frequency1[char] = 1

        for char in word2:
            if char in frequency2:
                frequency2[char] += 1
            else:
                frequency2[char] = 1

        return sorted(frequency1.values()) == sorted(frequency2.values())