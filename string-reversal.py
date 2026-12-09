a = input("Enter any string: ")

reversed = ""
for char in a:
    reversed = char + reversed

print(reversed)