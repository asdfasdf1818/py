## 원형 연결 리스트 전체 구현 ##

# 클래스 노드
class Node(object):
    def __init__(self):
        self.data = None
        self.link = None
        
# 함수 선언 부분
# 출력함수
def printNodes(start):
    current = head
    if current == None:
        return
    print(current.data, end=' ')
    while current.link != start:
        current = current.link
        print(current.data, end=' ')
    print()

# 생성함수
def makeCircularLinkedList(data):
    global head, pre, current, memory
    node = Node()
    node.data = data
    # 첫 번째 노드가 없는 경우
    if head == None:
        head = node
        node.link = head
        memory.append(node)
        return
    # 두 번째 노드부터 생성
    current = head
    while current.link != head:
        current = current.link
    current.link = node
    node.link = head
    memory.append(node)

# 삽입함수
def insert_data(findData, insertData):
    global head, pre, current, memory
    # 맨 앞에 삽입 시
    if findData == head.data:
        node = Node()
        node.data = insertData
        head = node
        node.link = head
        return
    # 중간에 삽입 시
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
    # findData가 없어 마지막에 삽입 시
    node = Node()
    node.data = insertData
    current.link = node
    node.link = head

# 삭제함수
def delete_data(deleteData):
    global pre, current, head, memory
    # 첫 번째 노드를 삭제하는 경우
    if deleteData == head.data:
        current = head # 현재 노드를 헤드노드로 지정
        head = head.link # 헤드를 다음 노드로 설정
        last = current 
        while last.link != current:
            last = last.link
        last.link = head # last노드를 노드 끝까지 이동시키고 last노드의 링크를 헤드에 연결한다.
        del(current) # 현재 노드를 삭제한다.
        return
    # 첫 번째 이후 노드를 삭제하는 경우
    current = head
    while current.link != head:
        pre = current
        current = current.link
        if current.data == deleteData:
            pre.link = current.link
            del(current)
            return

# 검색함수
def findNode(findData):
    global head, pre, current, memory
    current = head
    # 첫 번째 노드의 데이터가 findData인 경우
    if findData == current.data:
        return current
    # 첫 번째 이후 노드 탐방
    while current.link != head:
        current = current.link
        if current.data == findData:
            return current
    # findData를 찾지 못하면 빈 노드 반환
    return Node()

# 전역변수
pre, current, head = None, None, None
memory = []
soccerData = ['호날두', '메시', '비니시우스', '음바페', '홀란드']

# 메인함수
if __name__ == '__main__':
    for data in soccerData:
        makeCircularLinkedList(data)
    
    print('현재 생성된 노드 : ',end='')
    printNodes(head)
    
    print('\n--\'비니시우스\'노드 앞에\'호나우두\'노드를 추가--')
    insert_data('비니시우스', '호나우두')
    print('결과 : ',end=''); printNodes(head)
    
    print("\n--'음바페'노드를 제거--")
    delete_data('음바페')
    print('결과 : ',end=''); printNodes(head)
    
    print("\n--'홀란드'노드를 찾고 fNode에 저장--")
    fNode = findNode('홀란드')
    print('fNode의 데이터 :', fNode.data)
    
    print("\n--'즐라탄'노드를 찾기--")
    fNode = findNode('즐라탄')
    print("fNode의 데이터 :", fNode.data)