## section1 : 선형 리스트 기본

# 선형 리스트 (Linear List) : 데이터를 일정한 순서로 나열한 자료구조, 순차 리스트(Ordered List) 라고도 한다.
# 선형 리스트는 메모리에서도 차례로 저장된다 (배열), 4바이트만큼 (int)공간 확보 후 서로 붙어있다.

# 참고) 메모리의 물리적인 실제 주소는 id()함수를 통해 알 수 있다.

# 선형 리스트 삽입 : 삽입 위치의 기존 위치와 그 위에 존재한 데이터를 모두 한 바이트씩 옮겨야 한다.
# 선형 리스트 삭제 : 삽입 위치를 비워두지 않고 그 뒤의 데이터를 앞으로 당긴다. 마지막 빈칸을 제거한다.

## section2 : 선형 리스트 간단 구현
# 데이터 삽입 과정
'''
katok = ['다현', '정연', '쯔위', '사나', '지효']
print(katok)

katok.append(None)
print(katok)

katok[5] = '모모'
print(katok)

# 정연과 쯔위 사이에 미나를 삽입한다.
katok.append(None)
print(katok)

katok[6] = katok[5]
katok[5] = None
katok[5] = katok[4]
katok[4] = None
katok[4] = katok[3]
katok[3] = None
katok[3] = katok[2]
katok[2] = None
katok[2] = '미나'
print(katok)
'''

# 해당 과정을 for문을 통해 구현한다.
'''
def enList(List, index, value):
    List.append(None)
    cur = len(List) - 1 # None위치
    for _ in range(cur - index):
        List[cur] = List[cur - 1]
        List[cur - 1] = None
        cur -= 1

    List[index] = value
    
if __name__ == '__main__':
    katok = ['다현', '정연', '쯔위', '사나', '지효']
    enList(katok, 1, '미나') #미나를 정연 자리에 넣기
    print(katok)
'''

# 데이터 삭제 과정
'''
katok = ['다현', '정연', '쯔위', '사나', '지효']
print(katok)
# 정연을 리스트에서 삭제하고 싶은 경우
katok[1] = None
print(katok)
# 이제 None을 맨 끝으로 옮긴 후에 삭제해야한다.
katok[1] = katok[2]
katok[2] = None
print(katok)
katok[2] = katok[3]
katok[3] = None
print(katok)
katok[3] = katok[4]
katok[4] = None
print(katok)
# 이제 None을 삭제한다.
katok.pop()
print(katok)
'''

# 해당 과정을 for문으로 표현해본다
'''
def deList(List, curIndex):
    List[curIndex] = None
    lastIndex = len(List) - 1
    for _ in range(lastIndex - curIndex):
        List[curIndex] = List[curIndex + 1]
        List[curIndex + 1] = None
        curIndex += 1

    List.pop()

if __name__ == '__main__':
    katok = ['다현', '정연', '쯔위', '사나', '지효']
    deList(katok, 2)
    print(katok)
'''

## section3 : 선형 리스트의 일반 구현

# 배열에 None값을 추가하고 (배열길이 - 1)인덱스의 None값을 원하는 값으로 변경하는 과정을 통해 생성 함수를 구현

# 선형 리스트 생성 함수 add_data
'''
katok = [] # 빈 리스트

def add_data(friend):
    katok.append(None)
    kLen = len(katok)
    katok[kLen - 1] = friend

add_data('다현')
add_data('정현')
add_data('쯔위')
print(katok)
'''

# 배열에 값을 삽입 -> 1. None값 append 2. 지정 위치(인덱스)로 None값을 이동,
# 동시에 그 앞의 데이터들도 뒤로 옮기면서 이동 3. 지정 위치로 이동한 None값을 원하는 값으로 할당
'''
katok = ['다현', '정연', '쯔위', '사나', '지효']

def insert_data(position, friend):
    # 오류 처리
    if position < 0 or position > len(katok) - 1:
        print('데이터 삽입 범위를 벗어났습니다.')
        return

    # 리스트 마지막에 None값 추가
    katok.append(None)
    kLen = len(katok)
    
    for i in range(kLen - 1, position, -1):
        katok[i] = katok[i - 1]
        katok[i - 1] = None
    
    katok[position] = friend

if __name__ == '__main__':
    print("삽입 이전 : " + ', '.join(katok))
    insert_data(1, '미나')
    print("삽입 이후 : " + ', '.join(katok))
'''

# 데이터 삭제 : 1. 지정 위치를 None으로 만든다 -> 2. None을 가장 끝 인덱스로 이동한다.
# -> 3. 마지막 인덱스 자체를 삭제한다.
'''
katok = ['다현', '정연', '쯔위', '사나', '지효']

def delete_data(position):
    # 오류 처리
    if position < 0 or position > len(katok) - 1:
        print('데이터 삭제 범위를 넘어갔습니다.')
        return
    
    katok[position] = None
    kLen = len(katok)
    for i in range(position, kLen - 1):
        katok[i] = katok[i + 1]
        katok[i + 1] = None
    """
    #위의 for문을 사용해도 되지만 이렇게 써도 된다.
    for i in range(position + 1, kLen):
        katok[i - 1] = katok[i]
        katok[i] = None
    """
    del(katok[kLen - 1])

if __name__ == '__main__':
    print("삭제 이전 :", katok)
    delete_data(1)
    print("삭제 이후 :", katok)
'''

# 기본 선형 리스트의 완성
# 위의 모든 함수 3개를 통합하여 완전한 선형 리스트를 만든다.
'''
# 전역 변수 부분
katok = []
select = -1

# 선형 리스트 함수 부분 
def add_data(List, value):
    List.append(None)
    lLen = len(List)
    List[lLen - 1] = value
    
def insert_data(List, pos, value):
    if pos < 0 or pos >= (len(List) - 1):
        print('삽입 위치가 올바르지 않습니다.')
        return
    
    List.append(None)
    lLen = len(List)
    
    for i in range(lLen - 1, pos, -1):
        List[i] = List[i - 1]
        List[i - 1] = None
        
    List[pos] = value
    
def delete_data(List, pos):
    if pos < 0 or pos >= (len(List) - 1):
        print('삭제 범위가 올바르지 않습니다.')
        return
    
    List[pos] = None
    lLen = len(List)

    for i in range(pos, lLen - 1):
        List[i] = List[i + 1]
        List[i + 1] = None

    del(List[lLen - 1])

# 메인 함수 부분
def main():
    global katok, select
    katok = []
    
    while select != 4:

        select = int(input("선택하세요 (1:추가, 2:삽입, 3:삭제, 4:종료) : "))
        
        if select == 1:
            data = input('추가할 데이터 : ')
            add_data(katok, data)
            print("수행 결과 :", katok)
            
        elif select == 2:
            data = input('삽입할 데이터 : ')
            index = int(input('삽입할 위치 (인덱스) : '))
            insert_data(katok, index, data)
            print("수행 결과 :", katok)
            
        elif select == 3:
            index = int(input('삭제할 위치 (인덱스) : '))
            delete_data(katok, index)
            print("수행 결과 :", katok)
            
        elif select == 4:
            print(katok)
            exit
            
        else:
            print("1~4 중 하나만 입력하세요")
            continue

if __name__ == '__main__':
    main()
'''

## section4 : 선형 리스트의 응용

# 다항식(Polynomial)의 선형 리스트 표현
'''
# 간단생각
p(x) = 7x^3 - 4x^2 + 0x^1 + 5x^5
에서
계수를 [7, -4, 0, 5] 로 표시 가능하고
x의 지수는 3 -> 2 -> 1 -> 0 이므로 len(P(x) - 1) ~ 0이 될것이다.
'''
# 함수 선언 부분
'''
def printPoly(p_x):
    PolyStr = "P(x) = "
    term = len(p_x) - 1
    
    for i in range(len(p_x)):
        coef = p_x[i]
        if coef >= 0:
            PolyStr += '+'
        PolyStr += (str(coef) + f"x^{term} ")
        term -= 1
        
    return PolyStr

def calcPoly(x, p_x):
    resultValue = 0
    term = len(p_x) - 1
    
    for i in range(len(p_x)):
        resultValue += p_x[i] * (x ** term)
        term -= 1
    return resultValue

# 전역 변수 설정 부분
px = [7, -4, 0, 5] # 7x^3 - 4x^2 + 0x^1 + 5x^5

if __name__ == '__main__':
    pStr = printPoly(px)
    print(pStr)

    xValue = int(input("x 값 --> "))
    pxValue = calcPoly(xValue, px)
    print(pxValue)
'''

# selfstudy 3-2: 계수가 0인 항을 출력하지 않고 첫 항의 +는 출력하지 않음
'''
def printPoly(p_x):
    PolyStr = "P(x) = "
    term = len(p_x) - 1
    
    for i in range(len(p_x)):
        coef = p_x[i]
        # 계수가 0인 경우 건너뛰기
        if coef == 0:
            continue
        # 첫 번째 항의 짝수계수 앞에 +를 붙이지 않게 코딩
        if (coef >= 0 and i != 0):
            PolyStr += '+'
        PolyStr += (str(coef) + f"x^{term} ")
        term -= 1
        
    return PolyStr

def calcPoly(x, p_x):
    resultValue = 0
    term = len(p_x) - 1
    
    for i in range(len(p_x)):
        resultValue += p_x[i] * (x ** term)
        term -= 1
    return resultValue

# 전역 변수 설정 부분
px = [7, -4, 0, 5] # 7x^3 - 4x^2 + 0x^1 + 5x^5

if __name__ == '__main__':
    pStr = printPoly(px)
    print(pStr)

    xValue = int(input("x 값 --> "))
    pxValue = calcPoly(xValue, px)
    print(pxValue)
'''

# 특수 다항식 처리 프로그램 : 지수가 상당히 큰 다항식을 어떻게 처리하는가?
# 해결방안 : 계수와 항의 차수만 기억하는 방식을 사용한다.
'''
예를 들어 7x^300 -4x^20 +5x^0의 경우 
tx = [300, 20, 0]
px = [7, -4, 5]
로 표기할 수 있다.
'''
# 특수 다항식의 선형 리스트 표현과 계산 프로그램
'''
# 출력함수
def printPoly(t_x, p_x):
    polystr = "P(x) = "
    
    for i in range(len(t_x)): # len(p_x)여도 상관없음
        curTx = t_x[i] # t : term (항 차수)
        curPx = p_x[i] # p : coef (계수)
        if (i != 0) and (curPx >= 0):
            polystr += '+'
        polystr += str(curPx) + f"x^{str(curTx)}" + ' '

    print(polystr)

# 계산함수
def calcPoly(t_x, p_x, xValue):
    result = 0
    
    for i in range(len(t_x)):
        curPx = p_x[i]
        curTx = t_x[i]
        result += curPx * (xValue ** curTx)

    return result
    
#전역변수
tx = [300, 20, 0]
px = [7, -4, 5]

# 메인 코드 부분
def main():
    printPoly(tx, px)
    xValue = int(input("다항식에 들어갈 x값을 입력하세요 : "))
    resultPoly = calcPoly(tx, px, xValue)
    print("x 가 %d일때 다음 다항식의 값은 %d입니다." %(xValue, resultPoly))

if __name__ == '__main__':
    main()
'''
