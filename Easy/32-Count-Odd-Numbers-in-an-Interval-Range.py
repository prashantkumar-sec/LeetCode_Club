# DATE: 02/12/2026
#
# PROBLEM LINK:
# PROBLEM STATEMENT: Count Odd Numbers in an Interval Range
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given two non-negative integers low and high. Return the count of odd numbers between low and high (inclusive).
# Example 1:
# Input: low = 3, high = 7
# Output: 3
# Explanation: The odd numbers between 3 and 7 are [3,5,7].
#
# Example 2:
# Input: low = 8, high = 10
# Output: 1
# Explanation: The odd numbers between 8 and 10 are [9].
#
# Constraints:
# 0 <= low <= high <= 10^9
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# To count odd numbers in a range, we can observe a pattern: odd numbers appear at regular intervals. In any sequence starting from 0, odd numbers occur at positions 1, 3, 5, 7, and so on.
# If we look at the range from 0 to any number n:
# From 0 to 1: we have 1 odd number (which is 1)
# From 0 to 2: we have 1 odd number (which is 1)
# From 0 to 3: we have 2 odd numbers (1 and 3)
# From 0 to 4: we have 2 odd numbers (1 and 3)
# From 0 to 5: we have 3 odd numbers (1, 3, and 5)
# Notice the pattern: for any number n, the count of odd numbers from 0 to n is (n + 1) / 2 when using integer division. 
# This makes sense because roughly half of all numbers are odd, and we need to account for whether n itself is odd or even.
# Now, to find odd numbers in a range [low, high], we can use the principle of subtraction: 
# instead of counting directly in the range, we can count all odds from 0 to high, then subtract the odds from 0 to low - 1.
# The formula becomes: count(0 to high) - count(0 to low-1)
# Since count(0 to n) = (n + 1) / 2, we get:
# Count from 0 to high = (high + 1) / 2
# Count from 0 to low - 1 = low / 2
# Therefore, the answer is (high + 1) / 2 - low / 2
# 
#  __________________________________________________

########################################################
                    ##METHOD-I##
########################################################

class Solution:
    def countOdds(self, low: int, high: int) -> int:
        count = 0

        for i in range(low, high+1):
            if i%2 != 0:
                count += 1
        
        return count

## TLE

########################################################
                    ##METHOD-II##
########################################################


class SolutionII:
    def countOdds(self, low: int, high: int) -> int:
        return ((high+1)//2) - (low//2)


