# DATE: 10/12/2026
#
# PROBLEM LINK:
# PROBLEM STATEMENT: Goal Parser Interpretation
# DIFFICULTY: Easy
# __________________________________________________
# 
# You own a Goal Parser that can interpret a string command. The command consists of an alphabet of "G", "()" and/or "(al)" in some order. The Goal Parser will interpret "G" as the string "G", "()" as the string "o", and "(al)" as the string "al". 
# The interpreted strings are then concatenated in the original order.
# Given the string command, return the Goal Parser's interpretation of command.
#
# Example 1:
# Input: command = "G()(al)"
# Output: "Goal"
# Explanation: The Goal Parser interprets the command as follows:
# G -> G
# () -> o
# (al) -> al
# The final concatenated result is "Goal".
#
# Example 2:
# Input: command = "G()()()()(al)"
# Output: "Gooooal"
#
# Example 3:
# Input: command = "(al)G(al)()()G"
# Output: "alGalooG"
#
# Constraints:
# 1 <= command.length <= 100
# command consists of "G", "()", and/or "(al)" in some order.
# __________________________________________________
#
# INSIGHTS GAIN FROM THIS QUESTION: (ANY NOTES, IDEAS, NEW TRICKS / THIS WILL HELP IN QUICK REVISION)
# __________________________________________________
# 
# 1. Used while loop to traverse a string.
# 2. Used string slicing to check multiple characters.
# 3. command[i:i+2] extracts two characters.
# 4. command[i:i+4] extracts four characters.
# 5. Incrementing i by 1, 2, or 4 helps skip already interpreted characters.
# 6. Used if-elif conditions for pattern matching.
# __________________________________________________

########################################################
                    ##METHOD-I##
########################################################

class Solution:
    def interpret(self, command: str) -> str:
        result = ""
        i = 0

        while i < len(command):
            if command[i] == 'G':
                result += 'G'
                i += 1
            elif command[i:i+2] == '()' :
                result += 'o'
                i += 2
            elif command[i:i+4] == '(al)':
                result += 'al'
                i += 4

        return result

########################################################
                    ##METHOD-II##
########################################################

class SolutionII:
    def interpret(self, command: str) -> str:
        command = command.replace('()','o')
        command = command.replace('(al)','al')
        return command