N = int(input())

lst = list(map(int, input().split()))

median = sorted(lst)[len(lst) // 2]
print(median)
