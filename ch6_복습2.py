## 스택 전체 구현 (OOP)
"""
class Stack(object):
    def __init__(self, size):
        self.size = size
        self.top = -1
        self.stack = [None for _ in range(self.size)]
        
    def isStackFull(self):
        return self.top == self.size - 1
    
    def isStackEmpty(self):
        return self.top == -1
    
    def Push(self, insertData):
        if self.isStackFull():
            print('스택이 포화 상태입니다.')
            return
        self.top += 1
        self.stack[self.top] = insertData
        
    def Pop(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return
        out = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return out
    
    def peek(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return 
        return self.stack[self.top]
    
# 메인함수
if __name__ == '__main__':
    size = int(input('스택의 데이터 크기 입력 : '))
    stack = Stack(size)
    
    while True:
        select = int(input('\n스택 작업 선택 (1.삽입/2.추출/3.조회/4.종료) --> '))
        if select == 1:
            in_data = input('스택에 입력할 데이터 --> ')
            stack.Push(in_data)
            print(f'현재 스택 상태 : {stack.stack}')
        elif select == 2:
            output = stack.Pop()
            print(f'추출한 데이터 : {output}')
            print(f'현재 스택 상태 : {stack.stack}')
        elif select == 3:
            print(f'현재 스택의 top 값은 {stack.peek()}입니다.')
        elif select == 4:
            print('프로그램 종료'.center(11, '-'))
            break
        
        else:
            break
"""

# 응용 : 괄호검사
"""
class Stack(object):
    def __init__(self, size):
        self.size = size
        self.top = -1
        self.stack = [None for _ in range(self.size)]
        
    def isStackFull(self):
        return self.top == self.size - 1
    
    def isStackEmpty(self):
        return self.top == -1
    
    def Push(self, insertData):
        if self.isStackFull():
            print('스택이 포화 상태입니다.')
            return
        self.top += 1
        self.stack[self.top] = insertData
        
    def Pop(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return
        out = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return out
    
    def peek(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return 
        return self.stack[self.top]

# 괄호검사함수
def check_brackets(bStr):
    bracket_stack = Stack(100)
    for ch in bStr:
        if ch in '[{(<': # 여는 괄호를 스택에 삽입
            bracket_stack.Push(ch)
        elif ch in ']})>': # 닫는 괄호를 보면
            bracket = bracket_stack.Pop()
            if ch == ']' and bracket == '[':
                pass
            elif ch == '}' and bracket == '{':
                pass
            elif ch == ')' and bracket == '(':
                pass
            elif ch == '>' and bracket == '<':
                pass
            else: # 괄호 종류가 다름 -> 불일치, False반환
                return False
        else: # 괄호가 아닌 문자들은 무시
            pass
    if bracket_stack.isStackEmpty(): # 스택이 비어있으면
        return True
    else: # 괄호 검사 이후에도 스택에 괄호가 남아있으면 False반환
        return False
    
if __name__ == '__main__':

    bStr = input('괄호를 포함한 문자열을 입력하세요 : ')
    print(f'{bStr} --> {check_brackets(bStr)}')
"""

# 응용 : 파일 내용을 거꾸로 출력하기
class Stack(object):
    def __init__(self, size=100):
        self.size = size
        self.top = -1
        self.stack = [None for _ in range(self.size)]
        
    def isStackFull(self):
        return self.top == self.size - 1
    
    def isStackEmpty(self):
        return self.top == -1
    
    def Push(self, insertData):
        if self.isStackFull():
            return
        self.top += 1
        self.stack[self.top] = insertData
        
    def Pop(self):
        if self.isStackEmpty():
            return
        out = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return out
    
    def peek(self):
        if self.isStackEmpty():
            return 
        return self.stack[self.top]
    
if __name__ == '__main__':
    strStack = Stack()
    with open('진달래꽃.txt', 'r', encoding='UTF-8') as rfp:
        lineAry = rfp.readlines()
        
    # 출력
    print(' 원본 '.center(14,'-'))
    for line in lineAry:
        strStack.Push(line)
        print(line, end='')
    print()
        
    # 역 출력
    print('----- 거꾸로 처리된 결과 -----')
    while True:
        output = strStack.Pop()
        if output == None:
            break
        
        Str = ""
        for ch in output:
            Str = ch + Str
        print(Str, end='')
            
            
    