# Task 12. Simple calculator: evaluate an expression with +, -, *, /
# Example input: 45 + 3

s = input("Input: ").replace(" ", "")

# find the operator; start from index 1 so a leading minus (-5+2) belongs to the number
op_pos = -1
for i in range(1, len(s)):
    if s[i] in "+-*/":
        op_pos = i
        break

if op_pos == -1:
    print("Output: Invalid expression")
else:
    op = s[op_pos]
    try:
        a = float(s[:op_pos])
        b = float(s[op_pos + 1:])
    except ValueError:
        print("Output: Invalid expression")
    else:
        if op == "/" and b == 0:
            print("Output: Error, division by zero")
        else:
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            else:
                result = a / b

            # print 15 instead of 15.0
            if result == int(result):
                result = int(result)
            print("Output:", result)
