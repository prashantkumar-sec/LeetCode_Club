# DATE: 30/11/2026
#
# PROBLEM LINK: https://leetcode.com/problems/three-divisors/description/
# PROBLEM STATEMENT: Three Divisors
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given an integer n, return true if n has exactly three positive divisors. Otherwise, return false.
# An integer m is a divisor of n if there exists an integer k such that n = k * m.
#
# Example 1:
# Input: n = 2
# Output: false
# Explantion: 2 has only two divisors: 1 and 2.
#
# Example 2:
# Input: n = 4
# Output: true
# Explantion: 4 has three divisors: 1, 2, and 4.
#
# Constraints:
# 1 <= n <= 10^4
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# A divisor is a number that divides another number completely (remainder = 0).
# n % i == 0 checks whether i is a divisor of n.
# A counter variable can track the total number of divisors.
# Brute-force approach: iterate from 1 to n and count all divisors.
# Return count == 3 directly instead of using separate if-else statements.
# Time Complexity: O(n).
# Space Complexity: O(1).
# Optimization idea: Divisors come in pairs (i and n // i). Therefore, checking only up to √n can reduce the time complexity to O(√n).
# __________________________________________________


class Solution:
    def isThree(self, n: int) -> bool:
        count = 0
        
        for i in range(1, n+1):
            if n%i == 0:
                count += 1
        
        if count == 3:
            return True
        
        return False