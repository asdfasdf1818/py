## section0 : 생활 속 자료구조와 알고리즘
# 실제로 우리가 찾고자 하는 데이터는 멀리 떨어져 있을 수 있음 (마치 지도처럼)
# 따라서 거리는 멀지만 방문 순서대로 연결한 것이 연결 리스트로 구현 가능하다.

## section1 : 단순 연결 리스트의 기본
# 단순 연결 리스트

# 선형리스트는 배열(리스트)에 데이터를 차례대로 저장하므로 데이터의 실제 위치 순서로 구성된다.
# 연속하는 주변의 데이터들은 만약 정수형이라면 4바이트 크기의 간격으로 일정하게 떨어져 있다.

# 다만 단순 연결 리스트 (Singly Linked List) 구조는 데이터가 노드 구조로 되어 있고
# 각 노드는 자신의 데이터와 다음 노드를 가리키는 부분으로 구성되어있다.

# 선형리스트 : 배열 구성, 단순, 물리적 순서와 논리적 순서가 동일, 데이터 탐색 간단
# 다만, 데이터 삽입과 삭제 시 많은 작업이 필요해서 시간복잡도가 안좋다.

# 연결리스트 : 단순히 새로운 노드를 임의 위치에 준비한 후에 해당 노드의 앞 뒤 링크만 수정하면
# 기존 노드는 변경 없이 그대로 유지된다. 선형리스트로 인해 발생하는 오버헤드가 발생하지 않는다.

# 단순 연결 리스트의 원리
'''
노드 (Node) : 클래스의 객체로 구현

첫 번째 노드를 가리키는 헤드 (head) -> 헤드의 역할은 이전 노드로 돌아가지 못하는 단순 연결 리스트
단점을 보완하기 위해 다시 처음부터 진행 가능하도록 해준다.
'''

# 노드 삽입
'''
새로운 노드 생성 (임의 위치) -> 넣고자 하는 위치의 바로 앞 노드에 링크를 연결, 기존에 연결되고
있었던 이전 노드의 링크를 새로운 노드를 가리키도록 수정
'''

# 노드 삭제
'''
중간 노드를 삭제하려면 그냥 중간 노드의 앞 뒤 노드를 서로 링크하고 (앞 노드가 뒤 노드를 링크)
중간 노드만 삭제해주면 된다.
'''

## section2 : 단순 연결 리스트의 간단 구현

# 노드 생성과 연결
'''
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

node1 = Node()
node1.data = '다현'
print("링크 연결 이전 :",node1.data, node1.link)

# 노드 연결
node2 = Node()
node2.data = '정연'
node1.link = node2 # 첫 번째 노드의 링크에 두 번째 노드를 넣어서 연결한다. # 이 방식 중요

node3 = Node()
node3.data = '쯔위'
node2.link = node3

node4 = Node()
node4.data = '사나'
node3.link = node4

node5 = Node()
node5.data = '지효'
node4.link = node5

print(node1.data, end = ' ')
print(node1.link.data, end = ' ')
print(node1.link.link.data, end = ' ')
# 위의 줄과 동일 결과 : print(node2.link.data, end = ' ') # node1.link 가 node2 이므로
'''

# 노드 연속 출력 방법? : 첫 번째 노드를 현재 노드로 지정 -> 현재 노드를 가리키는 노드의 링크로 변경
# -> 이 과정 반복 (현재 링크가 None이 아닐 때 까지)
'''
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

node1 = Node()
node1.data = '다현'

node2 = Node()
node2.data = '정연'
node1.link = node2 # 첫 번째 노드의 링크에 두 번째 노드를 넣어서 연결한다. # 이 방식 중요

node3 = Node()
node3.data = '쯔위'
node2.link = node3

node4 = Node()
node4.data = '사나'
node3.link = node4

node5 = Node()
node5.data = '지효'
node4.link = node5

# 노드 탐색 및 출력
currentNode = node1
print("현재 노드 :", currentNode.data) # 최초 출력

while currentNode.link != None:
    currentNode = currentNode.link
    print("현재 노드 :", currentNode.data)
'''

# 노드의 삽입과 삭제
"""
# 노드 삽입 : 앞서 생성한 단순 연결 리스트 중간에 데이터를 삽입한다.
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

node1 = Node()
node1.data = '다현'

node2 = Node()
node2.data = '정연'
node1.link = node2

node3 = Node()
node3.data = '쯔위'
node2.link = node3

node4 = Node()
node4.data = '사나'
node3.link = node4

node5 = Node()
node5.data = '지효'
node4.link = node5
# 원하는 작업 : 정연과 쯔위 사이에 호날두 노드를 넣는다.

# 호날두 노느 생성 및 데이터 대입
Ronaldo = Node()
Ronaldo.data = '호날두'
# 일단 호날두의 링크에 쯔위 노드를 연결한다.
Ronaldo.link = node3
# 이제 쯔위의 노드는 호날두와 정연 모두가 가리키고 있다.
# 원하는것은 정연의 노드가 호날두의 노드를 가리키는 것이므로 정연의 노드 링크를 수정해준다.
node2.link = Ronaldo

# 노드를 순서대로 출력하여 확인한다.
currentNode = node1
print(currentNode.data, end=' ') # 최초 출력
while currentNode.link != None:
    currentNode = currentNode.link
    print(currentNode.data, end=' ')
# 삽입과정 개념화
'''
앞노드 -> 새노드 -> 뒤노드 를 구현하고자 할 때

새노드 = Node()
새노드.data = 값

새노드.link = 뒤노드
앞노드.link = 새노드
'''
print("\n----------------------------")
# 노드 삭제 : 쯔위 노드를 삭제해본다.

# 호날두의 링크에 사나 노드를 연결한다.
Ronaldo.link = node4
# 쯔위 노드를 삭제한다.
del(node3)

# 노드를 순서대로 출력하여 확인한다.
currentNode = node1
print(currentNode.data, end=' ') # 최초 출력
while currentNode.link != None:
    currentNode = currentNode.link
    print(currentNode.data, end=' ')
# 노드삭제 개념화
'''
앞노드 -> 뒷노드 : 현재 노드 삭제

앞노드.link = 뒷노드
del(현재노드)
'''
"""

## section3 : 단순 연결 리스트의 일반 구현
# 헤드 (첫 번째 노드만을 가리키는), 현재(current) : 현재 노드, 이전(pre) : 현재 노드의 바로 앞 노드

# 초기화
'''
memort = []
head, current, pre = [None] * 3
'''

# 데이터 입력 과정
'''
첫 번쨰 노드와 다음 노드들과 다르다.

-첫 번째 노드 : 빈 노드 생성 -> 데이터 입력 또는 가져오기 -> 첫 번째 노드를 헤드로 지정 -> 노드를 메모리에 삽입
node = Node()
node.data = dataArray[0]
head = node
memory.append(node)

- 그 다음 노드들 : 기존 노드를 임시 저장 -> 빈 노드 생성 -> 데이터 입력 또는 가져오기 -> 이전의 링크를 새 노드에 대입
-> 새 노드를 메모리에 넣음
pre = node
node = Node()
node.data = data # 두 번째 이후 노드
preNode.link = node
memory.append(node)
'''
# 일반 단순 연결 리스트의 생성 함수 완성
'''
# 노드 클래스 선언
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def printNodes(start):
    global current
    current = start # 첫 번째 노드인 head가 미리 저장되어 있어야 하는 이유이다.
    if current == None: # 메모리 공백일때 종료하도록
        return
    print(current.data, end = ' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()
    
# 전역 변수
memory = []
head, pre, current = None, None, None
dataArray = ['다현', '정현', '쯔위', '사나', '지효']

# 메인 코드 부분
def main():
    global memory, head, pre, current

    # 첫 번째 노드 생성
    node = Node()
    node.data = dataArray[0]
    head = node # printNodes함수에 사용할 것이다. 
    memory.append(node)

    # 두 번째 이후 노드 생성
    for data in dataArray[1:]:
        pre = node # 기존 노드 (마지막으로 생성된 노드)를 pre에 임시 저장한다.
        node = Node() # node에 새로운 빈 노드를 생성한다.
        node.data = data # node의 데이터값을 설정한다. 
        pre.link = node # pre의 링크를 새롭게 생성된 노드로 결정한다.
        memory.append(node) # 메모리에 노드를 추가한다.

    printNodes(head)
    
if __name__ == '__main__':
    main()
'''

# 노드 삽입
'''
노드 삽입은 맨 앞, 중간, 맨 뒤 삽입 방식이 모두 다르니 알아둘 필요가 있다.

1. 메모리 맨 앞에 삽입 시
    1. 새 노드 생성
    2. 새 노드의 링크가 기존 맨 앞의 노드를 가리키도록 설정한다.
    3. head노드를 새 노드로 지정한다.

-코드: 
node = Node() # 1번
node.data = 값
node.link = head # 2번
head = node # 3번

2. 중간 노드 삽입 시
    1. 헤드에서 시작해서 현재(current) 노드가 찾고자 하는 data값을 가지고 있는지 확인한다.
    2. 현재 노드를 이전(pre)노드로 저장하고, 현재 노드를 다음 노드로 이동시킨다. 현재 노드가 찾고자 하는 data값인지 확인한다.
    3. 현재 노드가 찾고자 하는 데이터 값일 때 까지 2번을 반복한다.
    4. 현재 노드가 찾고자 하는 데이터 값이라면 새 노드를 생성 후 새 노드의 링크를 현재 노드로 연결한다.
    5. 이전 노드의 링크를 새 노드로 지정한다.

-코드:
current = head # 시작 노드는 초기에는 현재 노드 역할을 한다.
while 마지막 노드까지:
    pre = current # 2번 과정
    current = current.link # 2번 과정
    if current.data == 찾고자하는값:
        node = Node() # 4번 과정
        node.data = 추가할값 
        node.link = current # 4번 과정
        pre.link = node # 5번 과정

3. 마지막 노드 삽입 시
    1. 중간 노드 삽입의 1~3과정 -> 데이터는 없을것이다 (들어있지 않으니까 맨 뒤 삽입임)
    2. 새 노드를 생성하고 현재 노드의 링크를 새 노드로 지정한다.

-코드:
current = head # 시작 노드는 초기에는 현재 노드 역할을 한다.
while 마지막 노드까지:
    pre = current # 2번 과정
    current = current.link # 2번 과정
    if current.data == 찾고자하는값:
        node = Node() # 4번 과정
        node.data = 추가할값 
        node.link = current # 4번 과정
        pre.link = node # 5번 과정

    else: # 마지막 경우까지 data를 찾지 못한 경우
        node = Node()
        node.data = 추가값
        current.link = node
'''

# 노드 삽입 함수의 완성
'''
# 클래스 노드 객체 생성 부분
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def insertNode(findData, insertData):
    global head, current, pre

    # 첫 번째 항에 삽입 (따로 처리함)
    if head.data == findData:
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return

    # 중간 노드 삽입과 마지막 노드 삽입은 같이 수행한다. (중간 노드 삽입 실패 -> 마지막에 삽입)
    # 중간 노드 삽입
    current = head # 일단 현재는 최초의 노드에 있는 중
    while current.link != None:
        pre = current
        current = current.link
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return

    # 마지막에 노드 삽입 -> 346행의 if문에서 while문을 다 돌 동안 하나도 findData를 못찾을 시
    node = Node()
    node.data = insertData
    current.link = node # current.link는 None인 상태 (마지막 노드) 이었을 것 -> 새 노드를 할당해준다.
        
def printNodes(start):
    global current
    
    current = start
    # 현재 연결 리스트에 아무런 항목이 없을 경우
    if current == None:
        return

    print(current.data, end = ' ')
    while current.link != None:
        current = current.link
        print(current.data, end = ' ')
    print()
        

# 전역 변수 부분
memory = []
pre, current, head = None, None, None
dataArray = ['다현', '정현', '쯔위', '사나', '지효']

# 메인 함수 부분
def main():
    global memory, pre, current, head

    # 연결 리스트 생성 부분
    node = Node()
    node.data = dataArray[0]
    head = node # 헤드에 첫 번쨰 배열 요소를 데이터로 가지는 노드 지정
    memory.append(node)
    # 두 번째 이후 노드
    for data in dataArray[1:]:
        pre = node
        node = Node()
        node.data = data
        pre.link = node
        memory.append(node)

    printNodes(head)

    # 쯔위 자리에 호날두를 삽입
    insertNode('쯔위', '호날두')
    printNodes(head)
    
if __name__ == '__main__':
    main()
'''

# 노드 삭제
'''
노드 삭제는 맨 앞의 노드를 삭제할 때와 나머지 노드를 삭제할 때로 나누어 생각해 볼 수 있다.

1. 첫 번째 노드 삭제
    1. 현재 노드(current)를 삭제할 노드인 헤드(head)와 동일하게 만든다.
    2. 헤드(head)를 삭제할 노드의 링크가 가리키던 다음 노드로 변경한다.
    3. 현재 노드 제거한다.
-코드:
current = head
head = head.link
del(current)

2. 첫 번째 외 노드 삭제
    1. 헤드에서 시작해서 현재 노드가 찾는 값인지 확인한다.
    2. 현재 노드를 이전 노드(pre)로 저장하고, 현재 노드를 다음 노드로 이동시킨다. 그리고
    현재 노드가 찾고 있는 노드인지 확인한다.
    3. 현재 노드가 찾고 있는 노드일 때 까지 2번을 반복한다.
    4. 현재 노드가 찾고 있는 노드라면 이전 노드의 링크를 현재 노드의 링크로 지정한다.
    5. 현재 노드를 메모리에서 삭제한다.
-코드:
current = head
while current.link != None:
    pre = current
    current = current.link
    if current == findData:
        pre.link = current.link # 이전 노드가 가리키는 화살표를 현재 삭제할 노드가 가리키는 화살표의 노드를 가리키도록 설정
    del(current)    
'''
# 노드 삭제 함수의 완성
'''
# 노드 클래스 선언
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수선언부분
def printNodes(start):
    global pre, current, head
    
    current = start
    if current == None:
        return
    print(current.data, end = ' ')
    while current.link != None:
        current = current.link
        print(current.data, end = ' ')
    print()

def insertNode(findData, insertData):
    global current, head, pre
    
    # 1. 처음 위치에 삽입
    if head.data == findData:
        node = Node()
        node.data = insertData
        node.link = head # 새 노드의 링크로 헤드 노드가 가리키는 노드(head.link)를 지정
        head = node # 헤드 노드를 새 노드로 지정
        return
    
    # 2. 중간 위치에 삽입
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
        
    # 3. 끝자리에 삽입 (2의 과정을 지켰는데도 찾고자 하는 값이 원래 리스트에 없는 경우 등)
    node = Node()
    node.data = insertData
    current.link = node
    
def deleteNode(deleteData):
    global current, pre, head
    
    # 1. 첫 번째 노드를 삭제
    if head.data == deleteData:
        current = head
        head = head.link
        del(current)
        return

    # 2. 첫 번째 이외의 노드를 삭제
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data == deleteData:
            pre.link = current.link
            del(current)
            return

# 전역변수
memory = []
pre, current, head = None, None, None
arrayData = ['다현', '정연', '쯔위', '사나', '지효']

# 메인 함수 부분
def main():
    global head

    # 연결리스트 노드 생성 함수
    node = Node() # 최초 노드 생성 
    node.data = arrayData[0] # 최초 노드 데이터값은 arrayData의 0인덱스 값
    head = node # 연결리스트의 첫 번째 요소를 가리키는 head
    memory.append(node)
    
    for data in arrayData[1:]:
        pre = node # 이전 노드에 현재 노드인 node를 삽입
        node = Node() # 새로운 빈 노드 생성
        node.data = data # 새롭게 생긴 빈 노드에 데이터 생성
        pre.link = node # 이전 노드와 새로운 노드와의 연결
        memory.append(node)

    insertNode('쯔위', '호날두')
    printNodes(head)

    deleteNode('쯔위')
    printNodes(head)

if __name__ == '__main__':
    main()
'''

# 노드 검색 : 노드를 검색하는 방식, 검색할 데이터의 노드를 반환하는 방식
'''
1. 현재 노드(current)를 첫 번째 노드인 헤드(head)와 동일하게 만들고, 현재 노드가 검색할
데이터인지 비교한다. 검색할 데이터와 동일하다면 현재 노드를 반환한다.
2. 현재 노드를 다음 노드로 이동시키고 검색할 데이터와 동일핟마녕 현재 노드를 반환한다.
3. 2단계를 끝까지 반환하고 만약 검색할 데이터를 찾지 못했다면 None값을 반환한다.
'''
# 노드 검색 과정 코드
'''
# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 부분
def printNodes(start):
    global current
    
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()

def findNode(findData):
    global current, head
    
    current = head # 현재 노드를 헤드 노드와 같게 만들기
    if current.data == findData: # 첫 번째 노드부터 같을 시 처리
            return current
    while current.link != None:  
        current = current.link
        if current.data == findData:
            return current

    return Node() # 위의 while문을 진행해도 findData를 찾지 못했을 경우 빈 노드를 반환한다.

# 전역 변수 부분
memory = []
head, current, pre = None, None, None
dataArray = ['다현', '정연', '쯔위', '사나', '지효']

# 메인 함수 부분
if __name__ == '__main__':
    global head, pre, memory
    
    node = Node()
    node.data = dataArray[0]
    head = node
    memory.append(node)
    for data in dataArray[1:]:
        pre = node
        node = Node()
        node.data = data
        pre.link = node
        memory.append(node)

    printNodes(head)

    fNode = findNode('정연')
    print(fNode.data)
'''

## section4 : 단순 연결 리스트의 응용
# 이름과 연락처를 무작위로 입력하면 이름 순서대로 연결 리스트에 저장하는 기능
'''
# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None
 
# 함수 선언 부분
def printNodes(start):
    global current, head, memory, pre
    
    current = start
    if current == None:
        return
    print(current.data, end = ' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()

def makeSimpleLinkedList(namePhone): # namePhone은 리스트
    global pre, current, head, memory
    printNodes(head)

    node = Node()
    node.data = namePhone
    memory.append(node)
    # 첫 번쨰 노드일 때
    if head == None:
        head = node
        return
    # 첫 번째 노드보다 작을 때
    if head.data[0] > namePhone[0]:
        node.link = head
        head = node
        return
    # 중간 노드로 삽입하는 경우
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data[0] > namePhone[0]:
            pre.link = node
            node.link = current
            return
        
    # 마지막 노드 삽입 시 (이름이 가장 큰 경우)
    current.link = node
    
# 전역변수
memory = []
pre, current, head = None, None, None
dataArray = [['지민', '010-1111-1111'], ['정국', '010-2222-2222'], ['뷔', '010-3333-3333'],\
             ['슈가', '010-4444-4444'], ['진', '010-5555-5555']]

# 메인 코드 부분
def main():
    for data in dataArray:
        makeSimpleLinkedList(data)

    printNodes(head)
    
if __name__ == '__main__':
    main()
'''

# selfstudy 4-2 : 전화번호 대신 dataArray에 키를 사용한다. 키 순서대로 단순 연결 리스트를 생성한다.

# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수선언
def printNodes(start):
    global current, pre, head, memory

    current = start
    
    # 노드 불러오기 실패 시 오류 처리
    if current == None:
        return
    
    print(current.data, end=' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()

def makeSimpleLinkedList(nameHeight):
    global pre, current, head, memory
    printNodes(head)
    
    node = Node()
    node.data = nameHeight
    memory.append(node)
    # 첫 번쨰 노드일 때
    if head == None:
        head = node
        return
    # 첫 번째 노드보다 작을 때 (가장 작은 키)
    if nameHeight[1] < head.data[1]:
        node.link = head
        head = node
        return
    
    # 중간, 마지막 삽입
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if nameHeight[1] < current.data[1]:
            node.link = current
            pre.link = node
            return
    # 마지막
    current.link = node

# 전역변수
dataArray = [['지민', 180], ['정국', 177], ['뷔', 183],['슈가', 175], ['진', 179]]
memory = []
pre,current,head = None, None, None

# 메인함수
if __name__ == '__main__':    
    for data in dataArray:
        makeSimpleLinkedList(data)
