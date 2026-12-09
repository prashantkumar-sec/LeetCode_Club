# DATE: 09/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/determine-if-string-halves-are-alike/description/
# PROBLEM STATEMENT: Determine if String Halves Are Alike
# DIFFICULTY: Easy
# __________________________________________________
# 
# You are given a string s of even length. 
# Split this string into two halves of equal lengths, and let a be the first half and b be the second half.
# Two strings are alike if they have the same number of vowels ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'). 
# Notice that s contains uppercase and lowercase letters.
# Return true if a and b are alike. Otherwise, return false.
#
# Example 1:
# Input: s = "book"
# Output: true
# Explanation: a = "bo" and b = "ok". a has 1 vowel and b has 1 vowel. Therefore, they are alike.
#
# Example 2:
# Input: s = "textbook"
# Output: false
# Explanation: a = "text" and b = "book". a has 1 vowel whereas b has 2. Therefore, they are not alike.
# Notice that the vowel o is counted twice.
#
# Constraints:
# 2 <= s.length <= 1000
# s.length is even.
# s consists of uppercase and lowercase letters.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. A string can be divided into two equal halves using its length.
#    First half:  s[:length//2]
#    Second half: s[length//2:]

# 2. range(length//2) traverses the first half.
#    range(length//2, length) traverses the second half.

# 3. The 'in' operator checks whether a character exists in another string.
#    Example: 'a' in 'aeiouAEIOU' -> True

# 4. Use a counter variable to count occurrences of specific characters.

# 5. Uppercase and lowercase vowels must both be considered.

# 6. Repeated vowels are counted separately.
#    Example: "book" contains two occurrences of 'o' in total.

# 7. Boolean comparison:
#    vowel_a == vowel_b directly returns True or False.
# __________________________________________________


class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        length = len(s)
        a = ''
        b = ''
        
        for i in range(length//2):
            a += s[i]
        for i in range(length//2, length):
            b += s[i]
        
        vowels = 'aeiouAEIOU'

        vowel_a = 0
        vowel_b = 0

        for i in a:
            if i in vowels:
                 vowel_a += 1
        
        for i in b:
            if i in vowels:
                vowel_b += 1
            
        return vowel_a == vowel_b