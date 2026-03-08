# 원형 연결 리스트 : 마지막 노드가 첫 번쨰 노드를 가리키도록 함 (순환 구조)

# 원형 노드 클래스의 간단 구현
"""
# 노드 클래스 자체는 변경없다.
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None
   
##  간단 구현
'''
# 첫 번째 노드 생성, 노드 데이터 설정
node1 = Node()
node1.data = '다현'

# 첫 번째 노드는 자기 자신을 가리키는 구조이다.
node1.link = node1

# 노드 연결
node2 = Node()
node2.data = '정연'

# 노드 1의 링크는 노드 2에 연결하고 이제 노드 2가 노드1과 연결되어 순환 구조를 이룬다.
node1.link = node2
node2.link = node1
'''

def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != start:
        current = current.link
        print(current.data, end=' ')
    print()
        
# 데이터가 5개인 원형 연결 리스트 생성해보기
node1 = Node()
node1.data = '다현'
node1.link = node1

node2 = Node()
node2.data = '정연'
node1.link = node2
node2.link = node1

node3 = Node()
node3.data = '쯔위'
node2.link = node3
node3.link = node1

node4 = Node()
node4.data = '사나'
node3.link = node4
node4.link = node1

node5 = Node()
node5.data = '지효'
node4.link = node5
node5.link = node1

printNodes(node1)
    
    
# 노드 삽입
'''
1. 새 노드를 생성하고 데이터를 입력한다.
2. 새 노드의 링크에 연결할 노드와 이미 연결된 노드를 복사한다. (링크가 복사된다.)
3. 이미 연결되어있었던 노드의 링크를 새 노드로 연결한다.
'''
# 현재 정연과 쯔위 사이에 새 노드를 삽입하고 싶다.
newNode = Node()
newNode.data = '호날두'
newNode.link = node2.link
node2.link = newNode

printNodes(node1)

# 노드 삭제
'''
1. 삭제할 노드의 링크가 가리키는 노드를 삭제할 노드 앞의 링크와 연결한다.
2. 삭제할 노드를 삭제한다.
'''
# '쯔위' 노드를 삭제해보자
newNode.link = node3.link
del(node3)

printNodes(node1)
"""

## 원형 연결 리스트의 일반 구현
"""
# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != start:
        current = current.link
        print(current.data, end=' ')
    print()
        
# 전역변수
memory = []
pre, current, head = None, None, None
dataArray = ['호날두', '메시', '음바페', '비니시우스', '홀란드']
# 원형연결리스트의 생성과정 일반
# 첫 번째 노드의 생성
node = Node()
node.data = dataArray[0]
head = node # 중요 부분
node.link = head
memory.append(node)
# 첫 번째 이후의 노드 생성
for data in dataArray[1:]:
    pre = node # 현재 노드를 임시로 저장한다
    node = Node() # 새 노드를 생성한다
    node.data = data 
    pre.link = node # 현재 노드의 링크를 새 노드에 연결한다.
    node.link = head # 새 노드의 링크를 헤드에 연결한다.
    memory.append(node)
    
print("1. 원형 연결 리스트의 생성 (일반) : ",end='')
printNodes(head)
"""

# 노드의 삽입

#1. 노드를 연결 리스트의 맨 앞에 삽입
''' 
    1. 새 노드 생성
    2. 새 노드의 링크로 헤드가 가리키는 노드를 지정
    3. 헤드가 가리키는 노드에서 시작해서 last를 다시 다음 노드로 변경하며
    마지막 노드 찾기
    4. 마지막 노드의 링크에 새 노드 저장
    5. 헤드 노드를 새 노드로 저장
# 코드
newNode = Node()
newNode.data = '호나우두'
newNode.link = head
last = head
while last.link != head:
    last = last.link
last.link = newNode
head = newNode

print("2. '호나우두'를 연결리스트 맨 앞에 삽입 : ",end='')
printNodes(head)
'''

#2. 노드를 연결 리스트의 중간에 삽입
'''
    1. 헤드에서 시작해서 현재 노드가 찾고 있는 노드인지 확인
    2. 현재 노드를 이전 노드로 지정, 현재 노드 다음노드로 이동
    현재 노드가 찾고 있는 노드인지 확인하면서 이동하기
    3. 2 반복 (찾을 때 까지)
    4. 새 노드 생성, 새 노드의 링크를 이전 노드의 링크로 지정
    5. 이전 노드의 링크를 새 노드에 연결
# 코드 : 음바페 앞에 카카를 추가하기
findData = '음바페'
insertData = '카카'

current = head
while current.link != head:
    pre = current
    current = current.link
    if current.data == findData:
        newNode = Node()
        newNode.data = insertData
        newNode.link = current
        pre.link = newNode
        
print("3. 음바페 앞 카카 추가 : ",end='')
printNodes(head)
'''
        
        


#3. 노드를 연결 리스트의 맨 끝에 삽입
'''
    1. 중간 노드 삽입 과정을 거침
    2. 마지막 노드까지 찾지 못했을 경우 우선 새 노드를 생성 후
    현재 노드의 링크를 새 노드로 지정한다. (현재 노드는 마지막 노드일 것이다.)
    3. 새 노드의 링크를 헤드가 가리키는 노드로 지정한다.
# 코드
newNode = Node()
newNode.data = '즐라탄'
current.link = newNode
newNode.link = head
'''

# 노드 삽입 함수의 완성
'''
# 노드클래스
class Node:
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def makeCircleLinkedList(data):
    global head, pre, current, memory
    if head == None:
        node = Node()
        node.data = data
        head = node
        node.link = head
        return # 첫 번째 노드를 생성하면 바로 함수를 닫는다.
    
    # 두 번째 노드부터는 여기서 노드 생성
    node = Node()
    node.data = data
    # 연결 리스트의 끝까지 이동한다. -> 이 while문은 이동만 하는거다.
    current = head
    while current.link != head:
        current = current.link
    # 연결 리스트의 링크를 노드로, 노드의 링크를 헤드로 지정해서 완성
    current.link = node
    node.link = head

def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != head:
        current = current.link
        print(current.data, end=' ')
    print()
     
def insert_data(findData, insertData):
    global memory, pre, head, current
    
    # 첫 번째 노드 앞에 삽입해야하는 경우
    if findData == head.data:
        node = Node()
        node.data = insertData
        node.link = head # 노드의 링크를 첫번째 노드로 설정
        # 마지막 노드 찾기, 마지막 노드는 last에 연결
        last = head 
        while last.link != head:
            last = last.link

        last.link = node # 마지막 노드의 링크를 새 노드로 지정
        head = node # 헤드링크를 새 노드로 재설정
        return # 즉시 종료
    
    # 중간 삽입 과정
    current = head
    while current.link != head:
        pre = current
        current = current.link
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return
        
    # 마지막 삽입 : findData를 못찾았고 current는 마지막 노드이다.
    node = Node()
    node.data = insertData
    current.link = node
    node.link = head
            
    
# 전역변수
memory = []
head, pre, current = None, None, None
arrayData = ['호날두', '메시', '비니시우스', '음바페', '홀란드']

# 메인 함수 부분
if __name__ == '__main__':
    for data in arrayData:
        makeCircleLinkedList(data)
        
    printNodes(head)
    print('--------------------------------------')
    
    print('1. 호날두 앞에 호나우두 삽입')
    insert_data('호날두', '호나우두')
    printNodes(head)
    
    print('2. 비니시우스와 음바페 사이에 레반도프스키 삽입')
    insert_data('음바페', '레반도프스키')
    printNodes(head)
    
    print('3. findData가 없을 시 마지막에 즐라탄을 추가하기')
    insert_data('퍼거슨', '즐라탄')
    printNodes(head)
'''

# 노드 삭제

# 1. 첫 번째 노드 삭제
'''
    1. 현재 노드를 삭제할 노드인 헤드노드와 동일하게 만든다.
    2. 헤드노드를 삭제할 노드의 링크가 가리키던 노드로 변경한다.
    3. 마지막 노드 찾기
    4. 마지막 노드의 링크에 헤드가 가리키는 노드를 지정한다.
    5. 현재 노드를 메모리에서 제거한다.
# 코드
current = head
head = head.link
last = head
while last.link != current:
    last = last.link
last.link = head
del(current)
'''

# 첫번째 노드 외 삭제
'''
    1. 헤드에서 시작해서 현재 노드의 데이터를 확인한다.
    2. 현재 노드를 임시노드로 저장하고 현재 노드를 한칸 앞으로 이동한다.
    3. 현재 노드가 찾던 데이터라면 이전 노드의 링크를 현재 노드의 링크로 지정한다.
    4. 현재 노드를 메모리에서 삭제한다.
# 코드
findData = data
current = head
while current.link != head:
    pre = current
    current = current.link
    if current.data == findData:
        pre.link = current.link
        del(current)
'''

# 노드 삭제 함수의 완성
"""
# 노드클래스
class Node:
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def makeCircleLinkedList(data):
    global head, pre, current, memory
    if head == None:
        node = Node()
        node.data = data
        head = node
        node.link = head
        return # 첫 번째 노드를 생성하면 바로 함수를 닫는다.
    
    # 두 번째 노드부터는 여기서 노드 생성
    node = Node()
    node.data = data
    # 연결 리스트의 끝까지 이동한다. -> 이 while문은 이동만 하는거다.
    current = head
    while current.link != head:
        current = current.link
    # 연결 리스트의 링크를 노드로, 노드의 링크를 헤드로 지정해서 완성
    current.link = node
    node.link = head

def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != head:
        current = current.link
        print(current.data, end=' ')
    print()
     
def delete_data(findData):
    global memory, pre, head, current
    
    # 첫 번째 노드를 삭제하는 경우
    if findData == head.data:
        current = head
        head = current.link
        last = head
        while last.link != current:
            last = last.link
        last.link = head
        del(current)
        return
    
    # 첫 번쨰 외 노드를 삭제하는 경우
    current = head
    while current.link != head:
        pre = current
        current = current.link
        if current.data == findData:
            pre.link = current.link
            del(current)
            return
    
# 전역변수
memory = []
head, pre, current = None, None, None
arrayData = ['호날두', '메시', '비니시우스', '음바페', '홀란드']

# 메인 함수 부분
if __name__ == '__main__':
    for data in arrayData:
        makeCircleLinkedList(data)
        
    printNodes(head)
    print('--------------------------------------')
    
    while True:
        what = input('어떤 선수를 제거할건가요? ')
        delete_data(what)
        printNodes(head)
        if what == '0':
            break
"""

# 노드 검색 + selfstudy 5-1
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None
    
# 함수 선언 부분
def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != start:
        current = current.link
        print(current.data, end=' ')
    print()

# 노드 검색 함수
def findNode(findData):
    global head, pre, current, memory
    current = head
    if findData == current.data:
        print('# 첫 노드에서 찾음 #')
        return current
    while current.link != head:
        current = current.link
        if current.data == findData:
            print('# 중간 노드에서 찾음 #')
            return current
    
    print('# 찾는 노드가 없음 #')
    return Node()

def makeCircleLinkedList(data):
    global pre, head, current, memory
    node = Node()
    node.data = data
    # 헤드노드가 없을 경우
    if head == None:
        head = node
        node.link = head
        return
    # 첫 번째 이후 생성
    current = head
    while current.link != head:
        current = current.link
    current.link = node
    node.link = head
    
# 전역 변수 부분
pre, current, head = None, None, None
memory = []
arrayData = ['호날두', '호나우두', '호나우지뉴', '메시', '음바페']

# 메인 함수 부분
if __name__ == '__main__':
    for data in arrayData:
        makeCircleLinkedList(data)
    
    # 원형 연결 리스트 검증
    last = current
    while last.link != head:
        last = last.link
    print('last의 링크 : {}'.format(last.link.data))
    
    printNodes(head)
    
    fNode = findNode('호나우지뉴')
    print('fNode의 데이터 : {0}'.format(fNode.data))
    
    fNode = findNode('즐라탄')
    print('fNode의 데이터 : {}'.format(fNode.data))