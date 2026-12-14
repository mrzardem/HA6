# Task 11. Convert a sentence into Title case
# (first letter of each word to uppercase)

s = input("Input: ")
words = s.split()

result = []
for w in words:
    result.append(w[0].upper() + w[1:])

print("Output:", " ".join(result))
