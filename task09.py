# Task 9. Determine if a string is a palindrome

s = input("Input: ")

if s == s[::-1]:
    print("Output: Palindrome")
else:
    print("Output: Not a palindrome")
