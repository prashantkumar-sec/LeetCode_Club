# DATE: 11/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/is-subsequence/
# PROBLEM STATEMENT:  Is Subsequence
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given two strings s and t, return true if s is a subsequence of t, or false otherwise.
# A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. 
# (i.e., "ace" is a subsequence of "abcde" while "aec" is not).
#
# Example 1:
# Input: s = "abc", t = "ahbgdc"
# Output: true
#
# Example 2:
# Input: s = "axc", t = "ahbgdc"
# Output: false
#
# Constraints:
# 0 <= s.length <= 100
# 0 <= t.length <= 10^4
# s and t consist only of lowercase English letters.
#
# Follow up: Suppose there are lots of incoming s, say s1, s2, ..., sk where k >= 109, and you want to check one by one to see if t has its subsequence. 
# In this scenario, how would you change your code?
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Two Pointers Technique: Use two pointers to traverse two strings simultaneously.
# 2. Subsequence: Characters must appear in the same relative order, but they don't need to be adjacent.
# 3. If characters match (`s[i] == t[j]`), move both pointers forward.
# 4. If characters don't match, move only `j` forward to search for the next character.
# 5. Loop Condition: `while i < len(s) and j < len(t)` prevents index out-of-range errors.
# 6. Return Condition: `i == len(s)` means all characters of `s` have been found in `t`.
# 7. Important Trick: No nested loops are required; a single traversal of `t` is sufficient.
# 8. Time Complexity: O(n), where n = len(t).
# 9. Space Complexity: O(1).
# 10. Pattern: Two Pointers + Strings + Subsequence Checking.t.
# __________________________________________________


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        i = 0
        j = 0

        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            
            j += 1
        return i == len(s)