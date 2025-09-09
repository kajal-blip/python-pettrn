n= int(input())
for i in range(1, 6):
    line = ""
    for j in range(1, i+1):
        if j % 2 == 1:
            line += str(j)
        else:
            line += " * "
    print(line)