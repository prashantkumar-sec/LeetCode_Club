# DATE: 06/12/2026
#
# PROBLEM LINK: https://leetcode.com/problems/defanging-an-ip-address/description/
# PROBLEM STATEMENT: Defanging an IP Address
# DIFFICULTY: Easy
# __________________________________________________
# 
# Given a valid (IPv4) IP address, return a defanged version of that IP address.
# A defanged IP address replaces every period "." with "[.]".
#
# Example 1:
# Input: address = "1.1.1.1"
# Output: "1[.]1[.]1[.]1"
#
# Example 2:
# Input: address = "255.100.50.0"
# Output: "255[.]100[.]50[.]0"
#
# Constraints:
# The given address is a valid IPv4 address.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Learned how to use split() to divide a string based on a delimiter.
# 2. Learned how to use join() to combine multiple strings using a separator.
# 3. split('.') removes the periods and creates a list of string parts.
# 4. '[.]'.join(parts) combines those parts with '[.]' between them.
# 5. String manipulation can sometimes solve problems without explicit loops.
# __________________________________________________


class Solution:
    def defangIPaddr(self, address: str) -> str:
        parts = address.split('.')
        defanged_ip = '[.]'.join(parts)

        return defanged_ip