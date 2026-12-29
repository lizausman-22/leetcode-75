# 345 reverse vowels of a string easy array/string

## Accepted code (language: python3)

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

## Proof of acceptance ![view submission](..\proofs\345-reverse-vowels-of-a-string.png)

## General intuitive explanation:

the question is asking to reverse the vowels found in a given string and keep the consonants as they are rewrite the word again.

so to solve this first we need to need identify the vowles and keep them in a separate list and reversing that because we want it reversed next is to creat a new result list to store the newly created string and then go throught the original string and identify wether each character is a vowel or a consonant and if the char is a vowel we append the first character frm our reversed collection of vowels to the result list if the char is consonant we append the char itself to the result string this way we can reverse the available vowels in a given string.

## Complexity analysis:

**time complexity**

n= length of the string
k= number of vowel letters available

step1: going through each char in s to find the avaialable vowel letters takes O(n)
step2: appending the found vowels in the found list takes O(1) amortized
       reversing the found list O(K)
step3: going through each char in the original string s takes O(n)
       accessing a vowel using its index found[j]
step4: appending the vowels and consonants take order O(1)
step5: joining all the characters in the list into a string is O(n)

therefore the time complexity will be: O(n)+O(k)+O(n)+O(n)
                                       
                                       k<= n

                                       O(4n)= O(n)

                                       So O(n)

**Space complexity**

- found: Stores up to k vowels → O(k).
- result: Stores all n characters → O(n).
- Final string created by join() → O(n).
- j: Stores one index → O(1).
Therefore: O(k)+O(n)+O(n)+O(1)

           =O(n)

## Edge cases

- the string doesnt have vowel letters, therefore the new string will be the original string itself. Example: "rhythm"
        Expected output: "rhythm"
- the string is entirely made from vowels, therefore the newly formed string will be just the original string reversed. Example: "aeiou"
                          Expected output: "uoiea"
- the string contains only one vowel letter. therefor the string remain in the exact same position it was first
- a string containing numbers, special characters, consonants. therefore none of these are reversed they remain in their position only the vowels are reversed. Example: "h3!llo"
                                                                     Expected output: "h3!llo"       
           
