## section0 : 생활 속 자료구조와 알고리즘
'''
스택 : LIFO 구조의 데이터형 (Last In First Out, 후입선출)

데이터를 삽입 : push, 데이터를 추출 : pop

스택의 현재 인덱스를 top으로 지정한다.

만약 스택이 아무것도 없이 비어있다면 top은 -1로 설정한다.
스택에 요소가 추가되면 top += 1, 요소가 추출되면 top -= 1을 한다.
'''

## section1 : 스택의 간단 구현
"""
'''
스택은 배열 형태로 구현할 수 있다. 미리 배열 크기를 지정한 후 
해당 크기의 빈 스택을 만들어본다.
'''
# 스택 생성 : stack, top 변수
'''
top을 +1 해준 다음 stack[top] 에 값을 넣으면 된다.
'''
capacity = int(input('스택의 크기 입력 : '))
stack = [None] * capacity
print(stack)
top = -1

# 데이터 삽입 : push
print('# 스택 push 기능입니다. #')
top += 1
stack[top] = '호날두'
print(stack)

top += 1
stack[top] = '메시'
print(stack)

top += 1
stack[top] = '음바페'
print(stack)

print('스택 상태'.center(9, '-'))
for i in range(len(stack)-1,-1,-1):
    print(stack[i])
    
# 데이터 추출 : pop
'''
임시 변수에 stack[top] 데이터를 집어넣는다''
stack[top] = None으로 설정한다.
top을 -1해준다.
'''
print('\n# 스택 pop기능입니다. #')
data = stack[top]
stack[top] = None
top -= 1
print('pop 1회 :', stack)
print(f'추출된 데이터는 {data}입니다.\n')

data = stack[top]
stack[top] = None
top -= 1
print('pop 2회 :', stack)
print(f'추출된 데이터는 {data}입니다.\n')

print('스택 상태'.center(9, '-'))
for i in range(len(stack) - 1, -1, -1):
    print(stack[i])
"""

## section3: 스택의 일반 구현

# 스택 초기화
'''
특정 변수에 스택의 크기를 저장하고 반복문으로 stack을 생성한다.
'''
'''
SIZE = 5 # 5칸 스택을 만들어본다
stack = [None for _ in range(SIZE)]
top = -1
print(stack)
'''

# 데이터 삽입 과정
# 스택 포화 확인 함수 : isStackFull()
'''
삽입할 때 스택이 이미 꽉 찼는지 확인하는 isFull()함수가 필요하다.
top 의 값이 스택의크기 - 1 과 같다면 스택이 꽉 찬 상태이다.
'''
'''
def isStackFull(): # 스택이 꽉 차있다면 True를 반환하는 함수이다.
    if SIZE - 1 == top:
        return True
    else:
        return False
    
SIZE = 5
stack = ['커피', '녹차', '꿀물', '콜라', '환타']
top = 4
print(isStackFull())
'''
# 스택 추가 함수: push(data)
'''
먼저 isStackFull함수를 통해 스택이 가득 차 있는지 확인 후 
스택이 비어있으면 채운다.
'''
'''
# 함수 선언 부분
def isStackFull():
    if top == SIZE - 1:
        return True
    else:
        return False

def push(data): 
    global SIZE, stack, top
    if isStackFull():
        print('스택이 포화 상태입니다.')
        return
    top += 1
    stack[top] = data
    
# 전역변수
SIZE = 5
stack = [None for _ in range(SIZE)]
top = -1

# 메인 함수 부분
if __name__ == '__main__':
    print(stack)
    push('호날두'); print(stack)
    push('메시'); print(stack)
    push('음바페'); print(stack)
    push('즐라탄'); print(stack)
    push('홀란드'); print(stack)
    push('비니시우스'); print(stack)
'''

# selfstudy 6-1 : push 함수만으로 isStackFull 기능 구현
'''
SIZE = 5
stack = [None for _ in range(SIZE)]
top = -1
arrayData = ['커피', '녹차', '꿀물', '콜라']

def push(data):
    global SIZE, stack, top
    if SIZE - 1 == top:
        print('스택이 포화 상태입니다.')
        return
    top += 1
    stack[top] = data
    
if __name__ == '__main__':
    for data in arrayData:
        push(data)
        
    print(stack)
    
    push('환타')
    print(stack)
    
    push('게토레이')
'''

# 데이터 추출 과정
# 스택 공백 확인 함수
"""
'''
데이터를 추출하기 이전 스택이 비어있지는 않은지 확인한다.
top 이 -1이면 True를, 아니면 False를 반환하는 isStackEmpty 함수를 만든다.
'''

def isStackEmpty():
    global top, stack, size
    if top == -1:
        return True
    else:
        return False

# 스택 데이터 추출 함수
'''
isStackEmpty함수로 우선 스택이 비어있는지 확인하고 
스택에 데이터가 있으면 그 데이터를 반환하는 함수이다.
'''

def myPop():
    global top, size, stack
    if isStackEmpty():
        print('스택이 공백 상태입니다.')
        return
    data = stack[top]
    stack[top] = None
    top -= 1
    return data

# 전역변수 부분
size = 5
top = -1
stack = [None for _ in range(size)]

top += 1
stack[top] = '호날두'
print(stack)


data = myPop()
print('추출한 데이터 -->', data)
print(stack)
print()

data = myPop() # 스택이 비어있는데 myPop()을 실행 -> 오류 메시지가 나옴
print('추출한 데이터 -->', data)
print(stack)
"""

# 스택 데이터 확인
'''
peek() 함수를 통해 top위치의 데이터를 확인한다
'''
"""
def isStackEmpty():
    global size, top, stack
    if top == -1:
        return True
    else:
        return False

def peek():
    global size, top, stack
    if isStackEmpty():
        return None
    return stack[top]

size = 5
stack = [None for _ in range(size)]
top = -1

if __name__ == '__main__':
    top += 1
    stack[top] = '호날두'
    print(stack)
    
    topData = peek()
    print('현재 top의 데이터 -->', topData)
"""

## 스택 완성 ##
"""
# 함수 선언 부분
def isStackFull():
    global size, stack, top
    if size - 1 == top:
        return True
    else:
        return False
    
def isStackEmpty():
    global size, stack, top
    if top == -1:
        return True
    else:
        return False
    
def push(data):
    global stack, size, top
    if isStackFull():
        print('스택은 포화 상태입니다.')
        return
    top += 1
    stack[top] = data
    
def Pop():
    global stack, size, top
    if isStackEmpty():
        print('스택은 공백 상태입니다.')
        return
    returnData = stack[top]
    stack[top] = None
    top -= 1
    return returnData

def peek():
    global top, size, stack
    if isStackEmpty():
        print('스택이 공백 상태입니다.')
        return None
    return stack[top]

def StackInitialization():
    global size, stack, top
    stack = [None for _ in range(size)]
    top = -1
    
# 전역변수 부분
size = 5
stack = [None for _ in range(size)]
top = -1

# 메인 함수 부분
if __name__ == '__main__':    
    dataArray = ['호날두', '메시', '호나우지뉴', '음바페', '홀란드']
    for data in dataArray:
        push(data)
    print('스택 :', stack)
    
    print('\n--Pop함수 사용--')
    data = Pop()
    print(stack)
    print('추출한 데이터 :', data)
    
    print('\n--Push함수 사용--')
    data = input('삽입할 데이터 입력 : ')
    push(data)
    print(stack)
    
    print('\n--Push함수 사용, 함수 포화 검사--')
    data = input('삽입할 데이터 입력 : ')
    push(data)
    print(stack)
    
    print('\n--peek함수 사용--')
    seekData = peek()
    print(stack)
    print('검색한 데이터 -->', seekData)
    
    print('\n--Pop함수 사용--, 함수 공백 검사')
    StackInitialization()
    data = Pop()
    print(stack)
    print('추출한 데이터 -->', data)
"""
    
## section4 : 스택 응용

# 웹 서핑에서 이전 페이지 돌아가기
# webbrowser 라이브러리 사용
'''
import webbrowser
webbrowser.open("URL")
'''
# 웹 브라우저로 방문한 사이트를 push하고 pop해서 역순으로 재방문한다.
"""
import webbrowser
import time

# 함수 선언 부분
def isFull():
    global top, size, stack
    if size - 1 == top:
        return True
    else:
        return False
    
def isEmpty():
    global size, stack, top
    if top == -1:
        return True
    else:
        return False
    
def push(data):
    global top, size, stack
    if isFull():
        print('스택이 포화 상태 입니다.')
        return
    top += 1
    stack[top] = data
    
def Pop():
    global stack, size, top
    if isEmpty():
        print('스택이 공백 상태 입니다.')
        return
    data = stack[top]
    stack[top] = None
    top -= 1
    return data

def peek():
    if isEmpty():
        print('스택이 공백 상태입니다.')
        return
    return stack[top]

# 전역 변수 부분
top = -1
size = 100
stack = [None for _ in range(size)]

# 메인 함수 부분
if __name__ == '__main__':
    urls = ['naver.com', 'nate.com', 'daum.net']
    
    # 사이트 방문
    for url in urls:
        push(url)
        webbrowser.open('http://' + url)
        print(url, end=' --> ')
        time.sleep(1)
        
    print('방문 종료')
    time.sleep(5)
    
    # 사이트 재방문
    while True:
        url = Pop()
        if url == None:
            break
        webbrowser.open('http://' + url)
        print(url, end=' --> ')
        time.sleep(1)
    print('재방문 종료')
"""

# 괄호의 매칭 검사
# 네 종류의 괄호 (),{},<>,[] 를 검사한다.
'''
1. 닫는 괄호를 만났을 때 스택은 비어 있지 않아야 한다.
2. 닫는 괄호를 만났을 때 추출한 괄호는 여는 괄호여야 한다.
3. 2를 만족해도 두 괄호의 종류가 같아야 한다.
4. 모든 수식의 처리가 끝나면 스택은 비어 있어야 한다.
'''
# 함수선언
def checkBrackets(string):
    for ch in string:
        # 첫 번째 : 여는 괄호를 스택에 push
        if ch in '(<{[':
            push(ch)
        elif ch in ')>}]': # 만약 닫는 괄호를 만난다면
            out = Pop() # 저장한 여는 괄호들을 하나씩 out에 저장한다.
            if ch == ')' and out == '(':
                pass
            elif ch == '}' and out == '{':
                pass
            elif ch == ']' and out == '[':
                pass
            elif ch == '>' and out == '<':
                pass
            else:
                return False
        else: # ch가 괄호가 아니면 전부 무시
            pass
        
    # 마지막 검사 : 스택이 비어있는지 확인하기
    if isEmpty():
        return True
    else:
        return False
        
def isFull():
    global top, size, stack
    if size - 1 == top:
        return True
    else:
        return False
    
def isEmpty():
    global top, size, stack
    if top == -1:
        return True
    else:
        return False

def push(data):
    global top, size, stack
    if isFull():
        return
    top += 1
    stack[top] = data
    
def Pop():
    global top, size, stack
    if isEmpty():
        return
    returnData = stack[top]
    stack[top] = None
    top -= 1
    return returnData

def peek():
    global top, size, stack
    if isEmpty():
        return
    return stack[top]

def StackInitialization():
    global size, stack, top
    stack = [None for _ in range(size)]
    top = -1
    
# 전역변수
size = 100
stack = [None for _ in range(size)]
top = -1

# 메인 함수 부분
if __name__ == '__main__':
    exprArray = ['(A + B)', ')A+B(', '((A+B) - C', '(A+B]',\
                 '(<A+{B-C}/[C*D]>)']
    
    for expr in exprArray:
        StackInitialization()
        print(expr,'-->',checkBrackets(expr))
