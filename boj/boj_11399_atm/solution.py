"""TODO:
- 상수

- 변수
    N : 사람 수
- 조건(제약사항)
    사람들이 줄을 서는 순서에 따라서 돈을 인출하는데 필요한 시간의 합이 달라지게 된다.

- 구하는 값
    각 사람이 돈을 인출하는데 필요한 시간의 합의 최솟값
- 아이디어
"""

N = int(input())
lst = list(map(int, input().split()))
lst.sort()

result = 0
length = len(lst)
for i in range(length):
    partial = 0
    for j in range(i + 1):
        partial += lst[j]
    result += partial

print(result)
