# DATE: 05/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/fizz-buzz/description/
# PROBLEM STATEMENT: Fizz Buzz
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given an integer n, return a string array answer (1-indexed) where:
# answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
# answer[i] == "Fizz" if i is divisible by 3.
# answer[i] == "Buzz" if i is divisible by 5.
# answer[i] == i (as a string) if none of the above conditions are true.
#
# Example 1:
# Input: n = 3
# Output: ["1","2","Fizz"]
#
# Example 2:
# Input: n = 5
# Output: ["1","2","Fizz","4","Buzz"]
#
# Example 3:
# Input: n = 15
# Output: ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"]
#
# Constraints:
# 1 <= n <= 10^4
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Use the modulo (%) operator to check divisibility.
# 2. A number divisible by both 3 and 5 is also divisible by 15.
# 3. Always check combined conditions before individual conditions.
# 4. Use if-elif-else to handle mutually exclusive conditions.
# 5. Convert integers into strings using str() before appending
#    them to a string array.
# 6. The loop range(1, n+1) ensures that both 1 and n are included.
# __________________________________________________

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        num = []

        for i in range(1,n+1):
            if i%3 == 0 and i%5 == 0:
                num.append("FizzBuzz")
            elif i%3 == 0:
                num.append("Fizz")
            elif i%5 == 0:
                num.append("Buzz")
            else:
                num.append(str(i))
        return num