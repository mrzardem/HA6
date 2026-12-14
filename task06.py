# Task 6. Remove all digits from a string

s = input("Input: ")

result = ""
for ch in s:
    if not ch.isdigit():
        result += ch

print("Output:", result)
