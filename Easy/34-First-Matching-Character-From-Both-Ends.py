# DATE: 04/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/first-matching-character-from-both-ends/description
# PROBLEM STATEMENT: First Matching Character From Both Ends
# DIFFICULTY: Easy
# __________________________________________________
# 
# You are given a string s of length n consisting of lowercase English letters.
# Return the smallest index i such that s[i] == s[n - i - 1].
# If no such index exists, return -1.
#
# Example 1:
# Input: s = "abcacbd"
# Output: 1
# Explanation:
# At index i = 1, s[1] and s[5] are both 'b'.
# No smaller index satisfies the condition, so the answer is 1.
#
# Example 2:
# Input: s = "abc"
# Output: 1
# Explanation:
# ​​​​​​​At index i = 1, the two compared positions coincide, so both characters are 'b'.
# No smaller index satisfies the condition, so the answer is 1.
#
# Example 3:
# Input: s = "abcdab"
# Output: -1
# Explanation:
# ​​​​​​​For every index i, the characters at positions i and n - i - 1 are different.
# Therefore, no valid index exists, so the answer is -1.
#
# Constraints:
# 1 <= n == s.length <= 100
# s consists of lowercase English letters.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. String Indexing: Use zero-based indexing to access characters in a string.
# 2. Reverse Indexing: s[n-i-1] accesses a character from the opposite end.
# 3. Symmetric Comparison: Compare characters at positions i and n-i-1.
# 4. Early Return: Use return i to immediately stop when the first match is found.
# 5. Smallest Index: Traversing from left to right guarantees the smallest matching index is returned.
# 6. Odd-Length String: The middle character always matches itself.
# 7. No Match: Return -1 if no matching characters are found.
#  __________________________________________________


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n):
            if s[i] == s[n-i-1]:
                return i
            
        return -1