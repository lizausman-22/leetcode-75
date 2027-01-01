class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        frequency = {}

        for num in arr:
            if num in frequency:
                frequency[num] += 1
            else:
                frequency[num] = 1

        frequencies = list(frequency.values())

        unique_frequencies = set(frequencies)

        return len(frequencies) == len(unique_frequencies)