# DATE: 08/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/to-lower-case/description/
# PROBLEM STATEMENT:To Lower Case
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given a string s, return the string after replacing every uppercase letter with the same lowercase letter.
#
# Example 1:
# Input: s = "Hello"
# Output: "hello"
#
# Example 2:
# Input: s = "here"
# Output: "here"
#
# Example 3:
# Input: s = "LOVELY"
# Output: "lovely"
#
# Constraints:
# 1 <= s.length <= 100
# s consists of printable ASCII characters.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Every uppercase English alphabet character has an ASCII
#    value between 65 and 90.
#
# 2. Every lowercase English alphabet character has an ASCII
#    value between 97 and 122.
#
# 3. Difference between uppercase and lowercase ASCII values = 32.
#
# 4. ord() converts a character into its ASCII/Unicode integer value.
#
# 5. chr() converts an integer value into its corresponding character.
#
# 6. We can convert uppercase to lowercase using:
#       chr(ord(i) + 32)
#
# 7. Used string traversal with a for loop.
#
# 8. Used if-else to handle uppercase and non-uppercase characters.
#
# 9. Python provides the built-in lower() method for string conversion.
#
# 10. Characters other than uppercase letters remain unchanged.
# __________________________________________________

########################################################
                    ##METHOD-I##
########################################################

class Solution:
    def toLowerCase(self, s: str) -> str:
        ans =""
        for i in s:
            if i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                ans += chr(ord(i)+32)
            else:
                ans += i

        return ans

########################################################
                    ##METHOD-II##
########################################################

class SolutionII:
    def toLowerCase(self, s: str) -> str:
        ans = s.lower()
        return ans

