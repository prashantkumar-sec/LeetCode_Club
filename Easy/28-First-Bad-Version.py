# DATE: 29/11/2026
#
# PROBLEM LINK: https://leetcode.com/problems/first-bad-version/description/
# PROBLEM STATEMENT: First Bad Version
# DIFFICULTY: Easy
# __________________________________________________
# 
# You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.
# Suppose you have n versions [1, 2, ..., n] and you want to find out the first bad one, which causes all the following ones to be bad.
# You are given an API bool isBadVersion(version) which returns whether version is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.
#
# Example 1:
# Input: n = 5, bad = 4
# Output: 4
# Explanation:
# call isBadVersion(3) -> false
# call isBadVersion(5) -> true
# call isBadVersion(4) -> true
# Then 4 is the first bad version.
#
# Example 2:
# Input: n = 1, bad = 1
# Output: 1
#
# Constraints:
# 1 <= bad <= n <= 2^31 - 1
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Binary Search can be applied to boolean conditions,
#    not just searching for a value in an array.
#
# 2. This is a monotonic pattern:
#    Good -> Good -> Good -> Bad -> Bad -> Bad
#
# 3. If mid is bad, keep mid in the search range:
#    right = mid
#
# 4. If mid is good, eliminate mid:
#    left = mid + 1
#
# 5. When left == right, we have found the first bad version.
#
# 6. Use left + (right - left) // 2 to calculate mid
#    safely and avoid potential integer overflow in languages
#    like Java and C++.
#
# 7. Binary Search reduces API calls from O(n) to O(log n).
# __________________________________________________


# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n

        while left < right:
            mid = (left+(right-left)//2)

            if isBadVersion(mid):
                right = mid
            else:
                left = mid +1
    
        return left