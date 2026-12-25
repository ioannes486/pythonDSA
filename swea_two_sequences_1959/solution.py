import sys
sys.stdin = open("./swea_two_sequences_1959/input.txt", "r")

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    
  # ///////////////////////////////////////////////////////////////////////////////////
  N, M = map(int, input().split())

  Ai = list(map(int, input().split()))
  Bj = list(map(int, input().split()))

  max_value = float("-inf")

  len_diff = N-M
  # N이 M보다 작을 때
  for i in range(abs(len_diff)+1):
    target_value = 0 
    if len_diff < 0:
      for j in range(N):
        target_value += (Ai[j]*Bj[i+j])
      max_value = max(max_value, target_value)
    elif len_diff > 0:
      for j in range(M):
        target_value += (Ai[i+j]*Bj[j])
      max_value = max(max_value, target_value)
    else:
      target_value += (Ai[i]*Bj[i])
      max_value = max(max_value, target_value)

  
  print(f"#{test_case} {max_value}")


    # ///////////////////////////////////////////////////////////////////////////////////
