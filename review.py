N = 2
path = []
used = [False] * 7
# 0,1,2중에서 두개를 뽑아서 순열을 만들기
def recur(x):
    if x == 2: # R을 결정하는 기저조건
        print(*path)
        return
    for i in range(1,7): # 중복순열에서 선택의 대상이 되는 숫자를 결정하기 n을 결정하는 조건
        # if used[i] == True:  # 중복을 제거하는 순열
        #     continue
        # used[i] = True
        path.append(i)
        recur(x+1)
        path.pop() # 바로 위 함수에서 append했던 거를 도로 팝한다.
        # used[i] = False


# 주사위 수의 눈의 합이 10 이하가 되는 경우의 수 출력하기
def dice(idx, cursum):
    global result
    if idx == 3:
        result += 1
        return

    if cursum > 10:
        return

    for i in range(1, 6):
        dice(idx+1, cursum + i)

# 주사위 눈 합의 모든 경우의 수 -> 독립시행이므로 중복순열?에 해당한다.
path = []
def dice2(idx, cursum):

    if cursum > 10: # 합이 10 이하인게 우선이다
        return


    if idx == 3:
        print(*path, "=" ,cursum)
        return



    for i in range(1, 6):
        path.append(i)
        dice2(idx+1, cursum + i)
        path.pop()


# result = 0
# dice2(0, 0)
# print(result)

cards = ['A','J','Q','K']
path = []
result = 0

# 4장 카드 중에서 5장을 중복순열로 픽해보고 트리플인 경우의 수를 다 더해보자
def is_triple(path):

    if path[0] == path[1] == path[2]: return True
    if path[1] == path[2] == path[3]: return True
    if path[2] == path[3] == path[4]: return True
    return False


# def perm(level):
#     global result
#     if level == 5:
#         if is_triple(path):
#             result += 1
#         return
#
#     for i in range(4):
#         path.append(cards[i])
#         perm(level+1)
#         path.pop()

# 글로벌을 안쓰고 하려면?
def perm(level):
    global result
    if level == 5:
        if is_triple(path):
            result += 1
        return

    for i in range(4):
        path.append(cards[i])
        perm(level+1)
        path.pop()

perm(0)
print(result)
