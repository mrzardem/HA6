# Task 10. Find the longest word in a string

s = input("Input: ")
words = s.split()

if len(words) == 0:
    print("Output: (empty string)")
else:
    longest = words[0]
    for w in words:
        if len(w) > len(longest):
            longest = w
    print("Output:", longest)
