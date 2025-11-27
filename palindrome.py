import sys
t
if len(sys.argv) == 2:
    text = sys.argv[1]
else:
    text = "madam"

if text == text[::-1]:
    result = "Palindrome"
else:
    result = "Not a Palindrome"

print("Input String:",text)
print("Result:",result)
