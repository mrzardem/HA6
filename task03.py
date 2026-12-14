# Task 3. Count the number of vowels in a string

vowels = "aeiouAEIOU"
s = input("Input: ")

count = 0
for ch in s:
    if ch in vowels:
        count += 1

print("Output: Vowels =", count)
