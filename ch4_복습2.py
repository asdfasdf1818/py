# 연결리스트 복습

# 클래스 노드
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
    
def insert_data(findData, insertData):
    global pre, current, head, memory
    
    # 첫 번쨰 노드 앞에 삽입 시
    if findData == head.data:
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return
    
    # 중간 이후 노드 삽입 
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
    
    # 마지막까지 findData가 없으면 그냥 추가
    node = Node()
    node.data = insertData
    current.link = node

def delete_data(findData):
    global pre, current, head, memory
    
    # 첫 번째 데이터인 경우
    if head.data == findData:
        current = head
        head = head.link
        del(current)
        return
    
    # 중간 이후 데이터인 경우
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data == findData:
            pre.link = current.link
            del(current)
            return
    
def findNode(findData):
    global pre, current, head, memory
    
    current = head
    # 첫 번쨰 데이터인 경우
    if findData == current.data:
        return current
    # 첫 번째 이후 데이터인 경우
    while current.link != None:
        current = current.link
        if current.data == findData:
            return current
    return Node() # 만약 끝까지 못찾으면 빈 노드 반환

def makeSimpleLinkedList(data): # 이름으로 오름차순 정렬
    global pre, current, head, memory
    
    node = Node()
    node.data = data
    memory.append(data)
    
    # 첫 번째 노드가 없을 시
    if head == None:
        head = node
        return
    # 첫 번째 앞에 노드 삽입
    if data < head.data:
        node.link = head
        head = node
        return
    
    # 첫 번째 이후 노드 삽입
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if data < current.data:
            node.link = current
            pre.link = node
            return
    
    # 마지막 노드에 입력
    current.link = node
        
# 전역변수 선언
memory = []
pre, current, head = None, None, None
arrayData = ['메시', '호날두', '음바페', '비니시우스']


# 메인 함수 부분
if __name__ == '__main__':
    
    # 이름 순으로 내림차순 정렬된 단순 연결 리스트가 만들어진다.
    for data in arrayData:
        makeSimpleLinkedList(data)
        
    printNodes(head)
    
    fnode = findNode('호날두')
    print('#호날두 노드 데이터 탐색 결과 : %s' %fnode.data)
    
    fnode = insert_data('호날두', '호나우두')
    print('#호나우두를 삽입한 결과 : ', end='')
    printNodes(head)
    
    delete_data('메시')
    print('메시를 삭제한 결과 : ',end='')
    printNodes(head)
    
