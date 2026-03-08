## 응용예제 1 : 헨젤과 그레텔의 집으로 돌아가기
"""
# 함수 선언 부분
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


# 전역변수
places = ['주황','초록','파랑','보라','빨강','노랑']
size = 6
stack = [None for _ in range(size)]
top = -1

# 메인함수
if __name__ == '__main__':
    
    # 과자 집에 가는 길 -> push와 같이 진행
    print('과자집에 가는 길 : ', end='')
    for place in places:
        push(place)
        print(place, end='-->')
    print('과자집')
    
    # 우리 집에 오는 길 -> Pop과 같이 진행
    print('우리집에 오는 길 : ',end='')
    while True:
        out = Pop()
        if out == None:
            break
        print(out, end='-->')
    print('우리집')
"""

## 응용예제 2 : 파일 내용을 완전히 거꾸로 출력하기
# 함수선언부분
def isFull():
    global size, stack, top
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
    global stack, size, top
    if isFull():
        return
    top += 1
    stack[top] = data

def Pop():
    global stack, size, top
    if isEmpty():
        return
    returnData = stack[top]
    stack[top] = None
    top -= 1
    return returnData

def peek():
    global stack, size, top
    if isEmpty():
        return
    return stack[top]

# 전역변수
size = 100
stack = [None for _ in range(size)]
top = -1

# 메인함수
if __name__ == '__main__':
    with open('진달래꽃.txt', 'r', encoding='UTF-8') as rtp:
        lines = rtp.readlines()
        
    print(' 원본 '.center(14, '-'))
    for line in lines:
        push(line)
        print(line, end='')
    print()
        
    print('\n----- 거꾸로 처리된 결과 -----')
    while True:
        # 한 줄 단위로 불러온다. -> 한 줄 단위로 거꾸로 쓰기를 진행할것이다.
        line = Pop()
        if line == None:
            break
        
        # 작은 스택을 만든다.
        miniStack = [None for _ in range(len(line))]
        miniTop = -1
        for ch in line: # 문자단위로 miniStack에 추가한다.
            miniTop += 1
            miniStack[miniTop] = ch
        while True:
            if miniTop == -1:
                break
            ch = miniStack[miniTop]
            miniTop -= 1
            print(ch, end='')
    