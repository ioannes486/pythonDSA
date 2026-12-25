import sys
from turtledemo.sorting_animate import disable_keys

sys.stdin = open("input2.txt", "r")

"""TODO:
- 상수
    
- 변수
    N 집의 개수
- 조건(제약사항)
    도로는 모든 집들 간에 이동이 가능하다
    모든 마을 사람들이 인수의 생일을 축하해주기 위해 x번 집으로 모인다
    간선이 단방향이기 때문에 사람들은 자기집으로 다시 돌아가는데 한번 선택한 길을 제외하고 다른 길을 선택해야 한다.
    오고가는 각각의 최단시간을 계산하고
    각 노드들의 최단시간 중에서 가장 오래 걸리는 노드의 시간을 출력하는 문제이다.
    
- 구하는 값
- 아이디어
"""

from heapq import heappop, heappush
# 2. 다익스트라 수행하기
def dijkstra(start_node):
    pq = [(0, start_node)]
    weights = [0] * (N+1)

    weights[start_node] = 0
    while pq:
        weight, node = heappop(pq)

        if weight > weights[node]:
            continue

        for next_node in range(N):
            if graph[node][next_node]:
                new_weight = weight + graph[node][next_node]

                if weights[next_node] <= new_weight:
                    continue

                weights[next_node] = new_weight
                heappush(pq, (new_weight, next_node))


    return weights[X]



    return
# 3. 다익스트라 두번 왔다갔다하기
def solve():
    # 4. 다익스트라 안에서 가지 않은 길만 가게 하기
    pass
T = int(input())
for test_case in range(1, T + 1):
    # 입력

    # 1. 인접행력 사용해서 입력받기
    N, M, X = map(int, input().split())
    graph = [[0] * (N+1) for _ in range(N+1)]
    temp = [list(map(int, input().split())) for _ in range(M)]
    for s, e, w in temp:
        graph[s][e] = w

    answer = dijkstra(4)

    # 출력
    print(f"#{test_case} {answer}")