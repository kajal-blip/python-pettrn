n = int(input())
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    for j in range(n-2*i+5):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()