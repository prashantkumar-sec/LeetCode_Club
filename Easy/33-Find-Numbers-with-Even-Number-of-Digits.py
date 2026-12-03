# DATE: 03/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/description/
# PROBLEM STATEMENT: Find Numbers with Even Number of Digits
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given an array nums of integers, return how many of them contain an even number of digits.
#
# Example 1:
# Input: nums = [12,345,2,6,7896]
# Output: 2
# Explanation: 
# 12 contains 2 digits (even number of digits). 
# 345 contains 3 digits (odd number of digits). 
# 2 contains 1 digit (odd number of digits). 
# 6 contains 1 digit (odd number of digits). 
# 7896 contains 4 digits (even number of digits). 
# Therefore only 12 and 7896 contain an even number of digits.
#
# Example 2:
# Input: nums = [555,901,482,1771]
# Output: 1 
# Explanation: 
# Only 1771 contains an even number of digits.
#
# Constraints:
# 1 <= nums.length <= 500
# 1 <= nums[i] <= 10^5
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Integer division (// 10) removes the last digit
#    of a positive integer.
#
# 2. Repeatedly dividing a number by 10 can be used
#    to count its digits.
#
# 3. Modulo operator (%) checks whether a number is
#    even or odd.
#
# 4. str() converts an integer into a string, and
#    len() gives the number of characters/digits.
#
# 5. Two approaches to solve digit-related problems:
#    - Mathematical approach (// 10)
#    - String conversion approach (str + len)
#
# 6. Both approaches have O(n * d) time complexity.
# __________________________________________________

########################################################
                    ##METHOD-I##
########################################################


class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count_even = 0

        for num in nums:
            count = 0
            n = num

            while n > 0:
                count += 1
                n = n//10
        
            if count%2 == 0:
                count_even +=1

        return count_even

########################################################
                    ##METHOD-II##
########################################################

class SolutionII:
    def findNumbers(self, nums: list[int]) -> int:

        count = 0
        
        for num in nums:
            num = str(num)
        
            if len(num)%2 == 0:
                count += 1
        
        return count
