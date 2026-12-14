# Task 2. Count the number of consonants in a string

vowels = "aeiouAEIOU"
s = input("Input: ")

count = 0
for ch in s:
    if ch.isalpha() and ch not in vowels:
        count += 1

print("Output: Consonants =", count)
