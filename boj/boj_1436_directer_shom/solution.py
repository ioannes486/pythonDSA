"""TODO:
- 상수

- 변수
    N = 10000보다 작거나 같은 자연수
- 조건(제약사항)
    6이 적어도 3개이상 연속으로 들어가야 함

- 구하는 값
    N 번째로 작은 종말의 수
    적어도 3개이상

- 아이디어

"""

N = int(input())


def solve():
    if N == 1:
        return 666
    cnt2 = 1
    for j in range(667, 2100000000):
        number = j
        cnt = 0

        while number > 0:
            digit = number % 10
            if digit == 6:
                cnt += 1
            else:
                cnt = 0

            if cnt >= 3:
                cnt2 += 1
                break

            number //= 10

        if cnt2 == N:
            return j


print(solve())
