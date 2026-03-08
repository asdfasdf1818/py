## 응용예제 1 : (카톡친구, 카톡횟수) 가 들어있는 리스트 데이터 조작, 횟수별로 내림차순 정렬되도록
# 이름과 횟수를 입력하면 프로그램에서 자동으로 자신의 순위를 찾아 삽입하도록 한다.
# 함수 선언부분
'''
def find_and_insert_data(friend, k_count):
    kLen = len(katok)
    Pos = -1 # 일단 현재 순위를 -1위로 기록만 해놓는다.
    
    for i in range(kLen):
        if katok[i][1] <= k_count:
            Pos = i # 일일히 Pos를 더하지 않고 특정 i값을 Pos값으로 설정하면 된다.
            break

    insert_data(Pos, (friend, k_count))
    
def insert_data(position, friend): # *friend -> friend는 튜플로 받는다.
    global katok
    katok.append(None)
    kLen = len(katok)

    for i in range(kLen - 1, position, -1):
        katok[i] = katok[i - 1]
        katok[i - 1] = None

    katok[position] = friend
    

# 전역변수
katok = [('다현', 200), ('정연', 150), ('쯔위', 90), ('사나', 30), ('지효', 15)]

# 메인 함수 부분
def main():
    while True:
        Friend = input('추가할 친구 --> ')
        if Friend == 'END':
            break
        KatokFrequency = int(input('카톡 횟수 --> '))
        find_and_insert_data(Friend, KatokFrequency)
        print(katok)

if __name__ == '__main__':
    main()
'''

## 응용예제 2 : 특수 다항식의 선형 리스트 표현과 계산 프로그램을 이차원 리스트로 구현하기
'''
# 함수 선언 부분
def printPoly(p_x):
    polyStr = "P(x) = "
    
    for i in range(len(p_x[0])):
        term = p_x[0][i] # 차수
        coef = p_x[1][i] # 계수
        if i != 0 and coef >= 0:
            polyStr += '+'
        polyStr += str(coef) + f"x^{term}" + " "

    return polyStr
    
def calcPoly(p_x, xValue):
    result = 0
    
    for i in range(len(p_x[0])):
        term = p_x[0][i]
        coef = p_x[1][i]
        result += coef * (xValue ** term)

    return result
        
# 전역변수
px = [[300, 20, 0], [7, -4, 5]] # px[0]이 차수, px[1]이 계수

# 메인함수부분
if __name__ == '__main__':
    pStr = printPoly(px)
    print(pStr)
    
    x = int(input("X 값 --> "))
    pxValue = calcPoly(px, x)
    
    print(pxValue)
'''
