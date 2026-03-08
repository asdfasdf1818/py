## 선형리스트 OOP 구현
"""
class SimpleList(object):
    def __init__(self):
        self.simpleList = []
        
    def add_data(self, insertData):
        self.simpleList.append(None)
        self.simpleList[len(self.simpleList) - 1] = insertData
        
    def insert_data(self, findpos, insertData):
        if findpos >= 0 and findpos <= len(self.simpleList) - 1:
            self.simpleList.append(None)
            Len = len(self.simpleList)
            for i in range(Len - 1, findpos, -1):
                self.simpleList[i] = self.simpleList[i - 1]
                self.simpleList[i - 1] = None
            self.simpleList[findpos] = insertData
        else:
            print('범위가 올바르지 않음')
            return 
        
    def delete_data(self, findpos):
        if findpos >= 0 and findpos < len(self.simpleList):
            Len = len(self.simpleList)
            self.simpleList[findpos] = None
            for i in range(findpos + 1, Len):
                self.simpleList[i - 1] = self.simpleList[i]
                self.simpleList[i] = None
            del(self.simpleList[len(self.simpleList) - 1])
            
        else:
            print('범위가 올바르지 않음')
            return
        
    def __str__(self):
        return str(self.simpleList[0:len(self.simpleList)])
    
if __name__ == '__main__':
    slist = SimpleList()
    select = -1
    
    while True:
        select = int(input("\n선형리스트 작업 입력 (1.추가/2.삽입/3.삭제/4.종료) -> "))
        if select == 1:
            data = input('추가할 데이터 -> ')
            slist.add_data(data)
            print('현재 선형 리스트 상태 ->', slist)
        elif select == 2:
            pos = int(input('삽입 위치(인덱스) -> '))
            data = input('삽입할 데이터 -> ')
            slist.insert_data(pos, data)
            print('현재 선형 리스트 상태 ->', slist)
        elif select == 3:
            pos = int(input('삭제할 데이터의 위치(인덱스) -> '))
            slist.delete_data(pos)
            print('현재 선형 리스트 상태 ->', slist)
        elif select == 4:
            print('작업 종료')
            break
        else:
            print('유효하지 않은 명령')
            continue
"""

## 단순 연결 리스트
"""
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None
        
# 함수 선언 부분
def add_data(data):
    global head, pre, current
    # 헤드가 None이라면
    if head == None:
        node = Node()
        node.data = data
        head = node
        return
    node = Node()
    node.data = data
    last = head
    while last.link != None:
        last = last.link
    last.link = node
    
def insert_data(findData, insertData):
    global head, pre, current
    # findData 가 head인 경우
    if head.data == findData:
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return
    # 중간에 삽입
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return
    # findData를 찾지 못한 경우 -> 마지막에 삽입
    node = Node()
    node.data = insertData
    current.link = node
    
def delete_data(findData):
    global head, pre, current
    current = head
    # head를 지우는 경우
    if current.data == findData:
        head = head.link
        del(current)
        return
    # 중간 데이터 지우는경우
    while current.link != None:
        pre = current
        current = current.link
        if current.data == findData:
            pre.link = current.link
            del(current)
            return
    # findData를 못찾은 경우
    return Node() # 빈 노드 반환

def printNodes(start):
    current = start
    print(current.data, end=' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()

        
# 전역변수
pre, current, head = None, None, None

# 메인함수 
if __name__ == '__main__':
    aryData = ['호날두', '메시', '즐라탄', '아구에로']
    print('# aryData에 있는 요소를 노드에 삽입')
    for data in aryData:
        add_data(data)
        printNodes(head)
    print('최종 노드 상태 : ', end='')
    printNodes(head)
    
    print('\n# 메시와 즐라탄 사이에 호나우두 삽입')
    insert_data('즐라탄', '호나우두')
    printNodes(head)
    
    print('\n# 헤드에 토레스 추가')
    insert_data('호날두', '토레스')
    printNodes(head)
    
    print('\n# 맨 끝에 비야 추가')
    insert_data('', '비야')
    printNodes(head)
    
    print('\n# 토레스 삭제')
    delete_data('토레스')
    printNodes(head)
    
    print('\n# 비야 삭제')
    delete_data('비야')
    printNodes(head)
"""

## 원형 연결 리스트
"""
# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def add_data(data):
    global head, pre, current
    # 헤드 자체가 없는 경우
    if head == None:
        node = Node()
        node.data = data
        head = node
        node.link = head # 첫 번째 노드는 자기 자신을 바라보도록 한다.
        return 
    # 헤드 이후의 노드 생성
    last = head
    while last.link != head:
        last = last.link
    node = Node()
    node.data = data
    last.link = node
    node.link = head
    return 

def insert_data(findData, insertData):
    global head, pre, current
    # 헤드 앞에 삽입 시
    if findData == head.data:
        node = Node()
        node.data = insertData
        last = head
        while last.link != head:
            last = last.link
        last.link = node
        node.link = head
        head = node
        return
    # 헤드 이후 삽입
    current = head
    while current.link != head:
        pre = current
        current = current.link
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = current
            return
    # 마지막부분에 노드가 삽입되는 경우
    node = Node()
    node.data = insertData
    current.link = node
    node.link = head
    
def delete_data(findData):
    global pre,current,head
    current = head
    # 헤드를 삭제하는 경우
    if current.data == findData:
        last = current
        while last.link != head:
            last = last.link
        head = current.link
        last.link = head
        del(current)
        return
    # 중간 노드를 삭제하는 경우
    while current.link != head:
        pre = current
        current = current.link
        if current.data == findData:
            pre.link = current.link
            del(current)
            return
        
    # 마지막 노드 삭제
    pre.link = head
    del(current)
    
def printNodes(start):
    current = start
    print(current.data, end=' ')
    while current.link != head:
        current = current.link
        print(current.data, end=' ')
    print()

def LinkFinder(data):
    global head, pre, current
    current = head
    while current.data != data:
        current = current.link
    return current.link.data
    
# 전역 변수 부분
head, pre, current = None, None, None

# 메인함수
if __name__ == '__main__':
    aryData = ['호날두', '메시', '즐라탄', '아구에로']
    print('# aryData에 있는 요소를 노드에 삽입')
    for data in aryData:
        add_data(data)
        printNodes(head)
    print('최종 노드 상태 : ', end='')
    printNodes(head)
    
    print('\n# 메시와 즐라탄 사이에 호나우두 삽입')
    insert_data('즐라탄', '호나우두')
    printNodes(head)
    
    print('\n# 헤드에 토레스 추가')
    insert_data('호날두', '토레스')
    printNodes(head)
    
    print('\n# 맨 끝에 비야 추가')
    insert_data('', '비야')
    printNodes(head)
    
    print('\n# 토레스 삭제')
    delete_data('토레스')
    printNodes(head)
    
    print('\n# 비야 삭제')
    delete_data('비야')
    printNodes(head)
    
    print('\n# 아구에로의 링크는 ? ')
    print(LinkFinder('아구에로'))
"""

## 이중 연결 리스트 
"""
class Node(object):
    def __init__(self):
        self.data = None
        self.nlink = None
        self.plink = None
        
# 함수 선언 부분
def makeDoublyLinkedList(data):
    global pre, current, head
    # head가 없는 경우
    if head == None:
        node = Node()
        node.data = data
        head = node
        return
    # 헤드가 있다면
    last = head
    while last.nlink != None:
        last = last.nlink
    node = Node()
    node.data = data
    last.nlink = node
    node.plink = last
    return

def insert_data(findData, insertData):
    global pre, current, head
    # 헤드 앞에 삽입하는 경우
    if findData == head.data:
        node = Node()
        node.data = insertData
        node.nlink = head
        head.plink = node
        head = node
        return
    # 중간 삽입
    current = head
    while current.nlink != None:
        pre = current
        current = current.nlink
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.nlink = current; current.plink = node
            node.plink = pre; pre.nlink = node
            return
    # 마지막에 삽입 시
    node = Node()
    node.data = insertData
    current.nlink = node
    node.plink = current

def delete_data(findData):
    global head, pre, current
    current = head
    # 첫 번쨰 헤드 삭제 시
    if current.data == findData:
        head = head.nlink
        # GEMINI 추가 : head의 plink를 끊어야한다.
        # head가 이미 있어야 이 코드를 실행해야 하므로 if문을 추가한다.
        if head != None: 
            head.plink = None
        del(current)
        return
    # 중간 노드 삭제 시
    while current.nlink != None:
        pre = current
        current = current.nlink
        if current.data == findData:
            pre.nlink = current.nlink
            # GEMINI 추가) current.nlink가 None이면 plink가 없으므로 오류 발생하는데 그것을 우회한다.
            if current.nlink != None: # 중간일때만 이 내용을 실행하도록 설정
                current.nlink.plink = pre
            return


def printNodesASC(start):
    current = start
    print(current.data, end=' ')
    while current.nlink != None:
        current = current.nlink
        print(current.data, end=' ')
    print()
    
def printNodesDES(start):
    current = start
    while current.nlink != None:
        current = current.nlink
    
    print(current.data, end=' ')
    while current.plink != None:
        current = current.plink
        print(current.data, end=' ')
    print()
    
# 전역 변수 부분
pre, current, head = None, None, None
# 메인 함수 부분

if __name__ == '__main__':
    aryData = ['호날두', '메시', '즐라탄', '아구에로']
    print('# aryData에 있는 요소를 노드에 삽입')
    for data in aryData:
        makeDoublyLinkedList(data)
    
    print('정방향 : ', end='')
    printNodesASC(head)
    print('역방향 : ', end='')
    printNodesDES(head)
    
    print('\n# 메시와 즐라탄 사이에 호나우두 삽입')
    insert_data('즐라탄', '호나우두')
    printNodesASC(head)
    
    print('\n# 헤드에 토레스 추가')
    insert_data('호날두', '토레스')
    printNodesASC(head)
    
    print('\n# 맨 끝에 비야 추가')
    insert_data('', '비야')
    printNodesASC(head)
    
    print('\n# 토레스 삭제')
    delete_data('토레스')
    printNodesASC(head)
    
    print('\n# 비야 삭제')
    delete_data('비야')
    printNodesASC(head)
"""

## 스택 OOP
"""
class Stack(object):
    def __init__(self, size):
        self.size = size
        self.top = -1
        self.stack = [None for _ in range(size)]
        
    def isStackFull(self):
        return self.top == self.size - 1
    
    def isStackEmpty(self):
        return self.top == -1
    
    def push(self, data):
        if self.isStackFull():
            print('스택이 포화 상태입니다.')
            return 
        self.top += 1
        self.stack[self.top] = data
    
    def pop(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return None
        returnData = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return returnData
    
    def peek(self):
        if self.isStackEmpty():
            print('스택이 공백 상태입니다.')
            return None
        return self.stack[self.top]
    
    def __str__(self):
        return str(self.stack[0:self.top + 1])
    
if __name__ == '__main__':
    stack1 = Stack(5)
    
    dataArray = ['비야', '호날두', '메시', '드록바', '토레스']
    for data in dataArray:
        stack1.push(data)
        print(stack1)
    print('스택 최종 상태 : ',end='')
    print(stack1)
"""

## 선형 큐 OOP
"""
class SequencialQueue(object):
    def __init__(self, size):
        self.size = size
        self.front = 0
        self.rear = 0
        self.squeue = [None for _ in range(self.size)]
        
    def isQueueFull(self):
        return self.rear == self.size - 1
    
    def isQueueEmpty(self):
        return self.rear == self.front
    
    def enQueue(self, insertData):
        if self.isQueueFull():
            print('선형 큐가 포화 상태입니다.')
            return
        self.rear += 1
        self.squeue[self.rear] = insertData
        
    def deQueue(self):
        if self.isQueueEmpty():
            print('선형 큐가 공백 상태입니다.')
            return None
        self.front += 1
        returnData = self.squeue[self.front]
        self.squeue[self.front] = None
        self.Relocation()
        return returnData
    
    def Relocation(self):
        for i in range(self.front + 1, self.size):
            self.squeue[i - 1] = self.squeue[i]
            self.squeue[i] = None
        self.rear -= 1
        self.front -= 1
    
    def __str__(self):
        return str(self.squeue[0:self.rear + 1])
# 메인 함수 부분
if __name__ == '__main__':
    select = -1
    size = int(input('선형 큐의 크기를 입력 -> '))
    queue1 = SequencialQueue(size)
    
    while True:
        select = int(input('\n# 선형 큐 작업 입력 (1.삽입/2.추출/3.종료) -> '))
        if select == 1:
            in_data = input('추가할 데이터를 입력 -> ')
            queue1.enQueue(in_data)
            print(f'현재 큐 상태 -> {queue1}')
        elif select == 2:
            out_data = queue1.deQueue()
            print(f'추출된 데이터 -> {out_data}')
            print(f'현재 큐 상태 -> {queue1}')
        elif select == 3:
            print('종료')
            break
        else:
            print('올바르지 않은 입력')
            continue
"""

## 원형 큐 OOP
"""
class CircularQueue(object):
    def __init__(self, size):
        self.size = size
        self.front = 0
        self.rear = 0
        self.cqueue = [None for _ in range(self.size)]
        # self.cqueue = [None] * self.size 는 너무 짜침
    
    def isQueueFull(self):
        return (self.rear + 1) % self.size == self.front 
    
    def isQueueEmpty(self):
        return self.front == self.rear
    
    def enQueue(self, insertData):
        if self.isQueueFull():
            print('원형 큐 포화 상태')
            return 
        self.rear = (self.rear + 1) % self.size
        self.cqueue[self.rear] = insertData
        
    def deQueue(self):
        if self.isQueueEmpty():
            print('원형 큐 공백 상태')
            return
        self.front = (self.front + 1) % self.size
        returnData = self.cqueue[self.front]
        self.cqueue[self.front] = None
        return returnData
    
    def __str__(self):
        return str(self.cqueue[:])

# 메인 함수 부분
if __name__ == '__main__':
    select = -1
    size = int(input('원형 큐의 크기를 입력 -> '))
    queue1 = CircularQueue(size)
    
    while True:
        select = int(input('\n# 원형 큐 작업 입력 (1.삽입/2.추출/3.종료) -> '))
        if select == 1:
            in_data = input('추가할 데이터를 입력 -> ')
            queue1.enQueue(in_data)
            print(f'현재 큐 상태 -> {queue1}')
        elif select == 2:
            out_data = queue1.deQueue()
            print(f'추출된 데이터 -> {out_data}')
            print(f'현재 큐 상태 -> {queue1}')
        elif select == 3:
            print('종료')
            break
        else:
            print('올바르지 않은 입력')
            continue
"""

## 스택을 응용한 괄호 검사
# 스택 클래스 부분
class Stack:
    def __init__(self, size=100):
        self.size = size
        self.top = -1
        self.stack = [None for _ in range(self.size)] 
        
    def isStackFull(self):
        return self.top == self.size - 1
    
    def isStackEmpty(self):
        return self.top == -1
    
    def push(self, data):
        if self.isStackFull():
            print('스택이 포화상태 입니다.')
            return
        self.top += 1
        self.stack[self.top] = data
        
    def pop(self):
        if self.isStackEmpty():
            print('스택이 공백상태 입니다.')
            return None
        returnData = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return returnData

# 함수 선언 부분
def bracket_check(Str):
    bracket = Stack()
    for ch in Str:
        if ch in '{[<(':
            bracket.push(ch)
        elif ch in '}]>)':
            out = bracket.pop()
            if out == '{' and ch == '}':
                pass
            elif out == '[' and ch == ']':
                pass
            elif out == '<' and ch == '>':
                pass
            elif out == '(' and ch == ')':
                pass
            else:
                return False
        else:
            pass
    if bracket.isStackEmpty():
        return True
    else:
        return False

# 메인함수부분
if __name__ == '__main__':
    
    Str = input('괄호를 포함한 문자열 입력 -> ')
    result = bracket_check(Str)
    
    print(f'{Str} --> {result}')
            