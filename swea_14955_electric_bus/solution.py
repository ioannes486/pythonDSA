
import sys
sys.stdin = open("./swea_14955_electric_bus/sample_input.txt", "r")

def b00ng_b00ng(K, N, M, battery_arr): # 1,3,5,7,9
  result = 0
  if battery_arr[0] > K:
    return 0  
  
  idx = battery_arr[0]
  battery_idx = 0
  while idx < N:
    if idx + K < battery_arr[battery_idx+1]:
      return 0
    
    if idx + K >= N:
      idx = N
      break
    
    for i in range(len(battery_arr)-1, -1, -1):
      if battery_arr[i] <= idx + K:
        result += 1
        idx = battery_arr[i]
        battery_arr = battery_arr[i+1 :]
        break
      if i == 0:
        result = 0
        idx = N
  return result

T = int(input())
for test_case in range(1, T + 1):
  K, N, M = map(int, input().split())
  battery_arr = list(map(int, input().split()))
  print(f"#{test_case} {b00ng_b00ng(K, N, M, battery_arr)}")
