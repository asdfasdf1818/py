## section1 : 재귀 호출의 개념
'''
Recursion은 자기 자신을 다시 호출하는 것
'''
# 박스를 10번 여는 재귀 호출
"""
def openBox():
    global count 
    print('종이 상자를 엽니다.')
    count -= 1
    if count == 0:
        print('반지를 넣고 반환합니다.')
        return
    openBox()
    print('종이 상자를 닫습니다.')
    
count = 10
openBox()
"""
'''
# 어떻게 작동하고 있는지?
함수 호출 시 종이상자를 연다는 print문은 수행하고 종이상자를 닫는다는 print문은
스택에 쌓여간다. count가 0이 되면 반지를 넣고 반환한다는 print문을 수행 수
그동안 스택에 쌓였던 openBox() 이후의 print문을 수행한다.
'''

## section2 : 재귀 호출 작동 방식의 이해
"""
# 숫자 합계 내기
sumValue = 0 
for n in range(10, 0, -1):
    sumValue += n
print('10+9+8+...+1 = %d' %sumValue)

# 숫자 합계 내기 (재귀함수 버전)
countValues = {i:i for i in range(1, 11)}

def Sum(n):
    countValues[n] += 1
    if n <= 1:
        return 1
    else:
        return n + Sum(n - 1)
    
print(Sum(10))
print(list(countValues.items())) # n의 호출 횟수 분석
"""

# 팩토리얼 반복문
"""
n = 4
facValue = 1 
for i in range(1, n+1):
    facValue *= i
print(facValue)
    

# 재귀함수를 통한 팩토리얼 구현
def factorial(n):
    if n <= 1:
        return 1
    else:
        return factorial(n - 1) * n
    
print(factorial(4))
"""

# 재귀 호출을 직접 보기
"""
def factorial(num):
    if num <= 1:
        print('1 반환')
        return 1
    print(f'{num} * {num - 1} 호출')
    retValue = factorial(num - 1) # 5, 4, 3, 2 순으로 push
    
    print(f'{num} * {num - 1}!(={retValue}) 반환') # 2부터 num이 나오는 이유는 스택의 Pop()연산이라 보면 된다.
    return num * retValue

print('\n5! =', factorial(5))
"""
# 기억할 것 -> 재귀 호출에 들어가는 명령은 스택에 쌓인다고 생각한다.

## section3 : 재귀 호출의 연습
# 우주선 발사 카운트다운
"""
def countDown(n):
    if n == 0:
        print('발사')
    else:
        print(n)
        countDown(n - 1)
        '''
        countDown(n - 1) # 이렇게 하면 역순으로 출력된다. (스택)
        print(n) # print(n)이 5부터 1까지 쌓이는데 다시 나올때는 1 부터 5 순으로 나오기 때문
        '''
countDown(5)
"""
# 별 모양 재귀 출력
"""
def printStairs(n):
    if n > 0:
        printStairs(n - 1)
        print('*' * n)
        # 마찬가지로 위 두개의 순서를 바꾸면 역순으로 출력된다.
printStairs(5)
"""

# 재귀 출력 2 스택 보기
"""
def printStairs2(n):
    if n > 0:
        printStairs2(n - 1)
        print('*' * n)
        
printStairs2(5)
"""

# 구구단 출력
"""
def gugu(dan, num):
    print(f'{dan} x {num} = {dan * num}')
    if num < 9:
        gugu(dan, num + 1)

for dan in range(2,10):
    print(f'## {dan}단 ##')
    gugu(dan, 1)
"""

# 구구단 출력 : selfstudy10-2
"""
def gugu(dan, num):
    print(f'{dan}x{num}={dan * num:2d}', end=' ')
    if dan < 9:
        gugu(dan + 1, num)

for num in range(1,10):
    gugu(2, num)
    print()
"""

# N제곱 계산
'''
tab = ''
def myPow(x, n):
    global tab
    tab += ' '
    if n == 0:
        return 1
    print(tab + '%d*%d^(%d - %d)' %(x, x, n, 1))
    return x * myPow(x, n - 1)

print('2^4')
print('답 -->', myPow(2,4))
'''

# 배열 합 계산
"""
import random

def arySum(arr, n):
    if n <= 0:
        return arr[0]
    return arySum(arr, n - 1) + arr[n]

ary = [random.randint(0,255) for _ in range(random.randint(10,20))]
print(ary)
print('배열 요소 합 :', arySum(ary, len(ary) - 1))
"""

# 피보나치 수
"""
def fibo(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n - 1) + fibo(n - 2)
    
print('피보나치 수 --> 0 1', end=' ')
for i in range(2, 20):
    print(fibo(i), end=' ')
"""

# 팰린드롬 확인 함수
def palindrome(pStr):
    if len(pStr) <= 1:
        return True
    
    if pStr[0] != pStr[-1]:
        return False
    
    return palindrome(pStr[1:len(pStr) - 1])
    
strAry = ['reavor', 'kayak', 'Borrow or Rob', '주유소의 소유주', '살금 살금']

for testStr in strAry:
    print(testStr, end=' --> ')
    testStr = testStr.lower().replace(' ', '')
    if palindrome(testStr):
        print('O')
    else:
        print('X')