A,B = map(int, input().split())

m = A - B

if m == -2 or m == 1:
    print("A")
elif m == -1 or m == 2:
    print("B")
