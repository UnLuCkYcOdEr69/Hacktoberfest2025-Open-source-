n = int(input("Enter the number of rows: "))

# Upper half including middle
for i in range(1, n + 1):
    spaces_before = " " * (i - 1)
    spaces_between = " " * ((2 * (n - i)) - 1)
    
    if i == n:
        print(spaces_before + str(i))
    else:
        print(spaces_before + str(i) + spaces_between + str(i))

# Lower half (mirror of upper)
for i in range(n - 1, 0, -1):
    spaces_before = " " * (i - 1)
    spaces_between = " " * ((2 * (n - i)) - 1)
    
    if i == n:
        print(spaces_before + str(i))
    else:
        print(spaces_before + str(i) + spaces_between + str(i))
