## 응용예제1 : 사용자가 입력한 정보 관리하기
# 이름, 이메일 입력 시 이메일 순서대로 단순 연결 리스트를 생성한다.
# 이름에서 그냥 enter을 누르면 입력 종료
'''
# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None

# 함수 선언 부분
def printNodes(start):
    global current, head, pre, memory
    current = start
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != None:
        current = current.link
        print(current.data, end = ' ')
    print()

def makeSimpleLinkedList(nameEmail):
    global pre, current, head, memory
    
    node = Node()
    node.data = nameEmail
    memory.append(node)
    # 첫 번째 노드인 경우
    if head == None:
        head = node # 주의 node = head를 하면 안된다.
        return
    
    # 첫 번째 노드보다 작으면
    if head.data[1] > nameEmail[1]:
        node.link = head
        head = node
        return
    
    # 중간, 끝 삽입
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data[1] > nameEmail[1]:
            node.link = current
            pre.link = node
            return
    # 끝 삽입 (만약 while문이 끝나도 노드 할당이 안되면 맨 마지막 노드로 설정)
    current.link = node
    
# 전역변수
memory = []
name, email = "", ""
pre, head, current = None, None, None

# 메인함수
if __name__ == '__main__':
    while True:
        name = input('이름 --> ')
        if name == '' or name == None:
            break
        email = input('이메일 --> ')

        nameEmail = [name, email]
        makeSimpleLinkedList(nameEmail)
        printNodes(head)
'''

## 응용예제 2 : 로또 추첨
# 1~45 숫자 6개를 뽑는 로또 추첨 프로그램, 뽑은 숫자는 순서대로 단순 연결 리스트로 저장한다.

import random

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
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()

def makeLottoList(num):
    global memory, head, current, pre

    node = Node()
    node.data = num
    memory.append(node)

    # 헤드가 없으면 첫 번쨰 노드를 해드로
    if head == None:
        head = node
        return

    # 첫 번째 노드보다 num이 작은 경우
    if num < head.data:
        node.link = head
        head = node
        return

    # 중간 삽입
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if num < current.data:
            node.link = current
            pre.link = node
            return

    # 끝 삽입
    current.link = node

def findNumber(num):
    global memory, pre, current, head

    if head == None: 
        return False
    
    current = head
    if current.data == num: # 첫 번째 노드 검사 -> 중복값이 있으면 True반환
        return True
    while current.link != None:
        current = current.link
        if current.data == num:
            return True
    return False # 모든 검사에도 중복값을 찾지 못했다면 False를 반환한다.

# 전역변수 부분
memory = []
head, current, pre = None, None, None

# 메인 함수 부분
if __name__ == '__main__':
    lottoCount = 0
    while True:
        lotto = random.randint(1, 45)
        if findNumber(lotto):
        # findNumber에서 중복값을 찾았다면 아래 명령 모두 무시 후 while문 재시행
            continue 
        lottoCount += 1 # 위의 조건문에서 중복값이 아니라는 판정(False)이어야 로또카운트가 올라간다.
        makeLottoList(lotto)
        if lottoCount >= 6:
            break

    printNodes(head)



