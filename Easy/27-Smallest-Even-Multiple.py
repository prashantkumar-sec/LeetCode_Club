# DATE: 28/11/2026
#
# PROBLEM LINK: https://leetcode.com/problems/smallest-even-multiple/
# PROBLEM STATEMENT: Smallest Even Multiple
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given a positive integer n, return the smallest positive integer that is a multiple of both 2 and n.
# Example 1:
# Input: n = 5
# Output: 10
# Explanation: The smallest multiple of both 5 and 2 is 10.
# Example 2:
# Input: n = 6
# Output: 6
# Explanation: The smallest multiple of both 6 and 2 is 6. Note that a number is a multiple of itself.
# Constraints:
# 1 <= n <= 150
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. The modulo operator (%) checks divisibility.
#    n % 2 == 0 means n is even.
#
# 2. If n is even, n itself is divisible by both n and 2.
#    Therefore, the smallest common multiple is n.
#
# 3. If n is odd, n is not divisible by 2.
#    Multiplying n by 2 makes it divisible by both n and 2.
#
# 4. This problem uses a simple mathematical observation
#    instead of a loop to search for the common multiple.
#
# 5. Alternative one-line solution:
#    return n if n % 2 == 0 else n * 2
#
# TIME COMPLEXITY: O(1)
# SPACE COMPLEXITY: O(1)
# __________________________________________________


class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n%2 == 0:
            return n
        else:
            return n*2