# Task 5. Find the first non-repeating character in a string

s = input("Input: ")

result = None
for ch in s:
    if s.count(ch) == 1:
        result = ch
        break

if result is None:
    print("Output: No non-repeating character")
else:
    print("Output:", result)
