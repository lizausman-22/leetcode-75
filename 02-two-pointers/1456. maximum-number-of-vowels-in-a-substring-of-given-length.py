class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        count = 0
        vowels = "aeiou"
        for i in range(k):
            if s[i] in vowels:
                count += 1
            max_count = count
            
        for i in range(k, len(s)):
            if s[i-k] in vowels:
                count -= 1
            if s[i] in vowels:
                count += 1
            if count > max_count:
                max_count = count
        
        return max_count