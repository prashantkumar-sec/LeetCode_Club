# DATE: 04/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/description/
# PROBLEM STATEMENT: Subtract the Product and Sum of Digits of an Integer
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given an integer number n, return the difference between the product of its digits and the sum of its digits.
#
# Example 1:
# Input: n = 234
# Output: 15 
# Explanation: 
# Product of digits = 2 * 3 * 4 = 24 
# Sum of digits = 2 + 3 + 4 = 9 
# Result = 24 - 9 = 15
#
# Example 2:
# Input: n = 4421
# Output: 21
# Explanation: 
# Product of digits = 4 * 4 * 2 * 1 = 32 
# Sum of digits = 4 + 4 + 2 + 1 = 11 
# Result = 32 - 11 = 21
#
# Constraints:
# 1 <= n <= 10^5
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
#
# 1. Use modulo (%) to extract the last digit.
# 2. Use integer division (//) to remove the last digit.
# 3. Initialize product = 1 (multiplicative identity).
# 4. Initialize total = 0 (additive identity).
# 5. Calculate sum and product simultaneously
#    inside a single while loop.
# 6. Avoid creating an unnecessary list when
#    digits can be processed directly.
# 7. Digit extraction using % and // is a
#    fundamental mathematical technique in DSA.
# __________________________________________________


class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        
        product = 1
        total = 0

        while n > 0:
            digit = n % 10

            product *= digit
            total += digit

            n //= 10

        return product - total