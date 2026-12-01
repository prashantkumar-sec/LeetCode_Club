# DATE: 01/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/description/
# PROBLEM STATEMENT: Number of Steps to Reduce a Number to Zero
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given an integer num, return the number of steps to reduce it to zero.
# In one step, if the current number is even, you have to divide it by 2, otherwise, you have to subtract 1 from it.
#
# Example 1:
# Input: num = 14
# Output: 6
# Explanation: 
# Step 1) 14 is even; divide by 2 and obtain 7. 
# Step 2) 7 is odd; subtract 1 and obtain 6.
# Step 3) 6 is even; divide by 2 and obtain 3. 
# Step 4) 3 is odd; subtract 1 and obtain 2. 
# Step 5) 2 is even; divide by 2 and obtain 1. 
# Step 6) 1 is odd; subtract 1 and obtain 0.
#
# Example 2:
# Input: num = 8
# Output: 4
# Explanation: 
# Step 1) 8 is even; divide by 2 and obtain 4. 
# Step 2) 4 is even; divide by 2 and obtain 2. 
# Step 3) 2 is even; divide by 2 and obtain 1. 
# Step 4) 1 is odd; subtract 1 and obtain 0.
#
# Example 3:
# Input: num = 123
# Output: 12
# Constraints:
#
# 0 <= num <= 10^6
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# Used a while loop to repeatedly execute operations until the number reaches zero.
# % 2 checks whether a number is even or odd:
# num % 2 == 0 → Even
# num % 2 != 0 → Odd
# // 2 performs integer division, removing the decimal part.
# count += 1 tracks every operation performed.
# Learned to solve the same problem using both iteration and recursion.
# In recursion, 1 + recursive_call() counts the current step plus the remaining steps.
# The base case (num == 0) prevents infinite recursion.
# Iterative solutions are generally more memory-efficient because they don't require a recursive call stack.
# __________________________________________________


########################################################
                    ##METHOD-I##
########################################################

class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0

        while num >0:

            if num % 2 == 0:
                num = num//2
                count += 1
            else:
                num = num-1
                count += 1
        return count

# run time 1ms

########################################################
                    ##METHOD-II##
########################################################

class SolutionII:
    def numberOfSteps(self, num: int) -> int:
        if num == 0:
            return 0

        if num%2 == 0:
            return 1 + self.numberOfSteps(num//2)

        return 1 + self.numberOfSteps(num - 1)

# run time 0ms