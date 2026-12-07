# DATE: 07/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/jewels-and-stones/
# PROBLEM STATEMENT: Jewels and Stones
# DIFFICULTY: Easy
# __________________________________________________
# 
# You're given strings jewels representing the types of stones that are jewels, and stones representing the stones you have. 
# Each character in stones is a type of stone you have. You want to know how many of the stones you have are also jewels.
# Letters are case sensitive, so "a" is considered a different type of stone from "A".
#
# Example 1:
# Input: jewels = "aA", stones = "aAAbbbb"
# Output: 3
#
# Example 2:
# Input: jewels = "z", stones = "ZZ"
# Output: 0
#
# Constraints:
#
# 1 <= jewels.length, stones.length <= 50
# jewels and stones consist of only English letters.
# All the characters of jewels are unique.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Iterating through a string:
#    We can directly iterate over each character of a string using a for loop.
#
# 2. Membership operator (in):
#    The 'in' operator checks whether a character exists in another string.
#
# 3. Counting occurrences:
#    Use a counter variable and increment it whenever a condition is satisfied.
#
# 4. Case sensitivity:
#    Python considers uppercase and lowercase characters different.
#    Example: 'a' != 'A'
#
# 5. Important observation:
#    We must iterate through stones, not jewels, because we need to count
#    how many stones are jewels.
#
# 6. Duplicate characters:
#    If the same jewel appears multiple times in stones, count every occurrence.
#
# 7. Time Complexity:
#    O(N * M), where N = length of stones and M = length of jewels.
#
# 8. Space Complexity:
#    O(1), excluding variables used by the program.
# __________________________________________________


class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0

        for i in stones:
            if i in jewels:
                count += 1
        
        return count