
import sys
sys.stdin = open("./swea_16945_babygin/input.txt", "r")

def babygin(number):
    cnt_arr = [0] * 12
    triplet_cnt = 0
    run_cnt = 0

    for i in range(6):
        cnt_arr[number % 10] += 1
        number //= 10

    idx = 0
    while idx < 10:
        if cnt_arr[idx] >= 3:
            cnt_arr[idx] -= 3
            triplet_cnt += 1
            continue

        if cnt_arr[idx] >= 1 and cnt_arr[idx+1] >= 1 and cnt_arr[idx+2]:
            cnt_arr[idx] -= 1
            cnt_arr[idx+1] -= 1
            cnt_arr[idx+2] -= 1
            run_cnt += 1
            continue
        idx += 1
    if run_cnt + triplet_cnt == 2:
        return 1
    else: 
        return 0

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    num_text = int(input())

    print(f"#{test_case} {babygin(num_text)}")


