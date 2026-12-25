import sys
sys.stdin = open("./swea_11811_number_card/sample_input.txt", "r")


def who_is_largest(N, numbers_string):
    arr = []

    # 숫자 원본배열 만드는 동시에 최댓값 구하기
    max_num = ""
    for number in numbers_string:
        if max_num < number:
            max_num = number
        arr.append(int(number))
        
    # 카운팅 배열 만들기
    max_num_integer = int(max_num)
    cnt_arr_length = max_num_integer+1
    cnt_arr = [0] * cnt_arr_length
    for i in range(N):
        cnt_arr[arr[i]] += 1

    # 최대 빈도수 구하기
    max_freq = 0
    max_freq_num = 0
    for j in range(cnt_arr_length):
        target_num = cnt_arr[j]
        if max_freq <= target_num: 
            max_freq = target_num
            max_freq_num = j
            
    return max_freq_num, max_freq

        

T = int(input())
for test_case in range(1, T + 1):
    N = int(input())

    numbers_string = input()

    max_num_integer = who_is_largest(N, numbers_string)[0]
    max_freq = who_is_largest(N, numbers_string)[1]

    print(f"#{test_case} {max_num_integer} {max_freq}")
