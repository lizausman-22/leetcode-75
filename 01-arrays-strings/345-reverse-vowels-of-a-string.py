class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"
        found = []

        for char in s:
            if char in vowels:
                found.append(char)

        found.reverse()

        result = []
        j = 0
        for char in s:
            if char in vowels:
                result.append(found[j])
                j += 1
            else:
                result.append(char)

        return "".join(result)


