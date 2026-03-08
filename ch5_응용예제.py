# 응용예제 2 : 이중 연결 리스트 구현하기

# 노드 클래스
class Node(object):
    def __init__(self):
        self.data = None
        self.flink = None # 앞 링크
        self.blink = None # 뒤 링크
        
# 함수 선언 부분
def makeDoublyLinkedList(data):
    global head, pre, current, memory
    node = Node()
    node.data = data
    # 헤드가 없는 경우
    if head == None:
        head = node
        return
    # 첫 번째 이후 노드 생성
    current = head
    while current.flink != None:
        current = current.flink
    current.flink = node # 새 노드를 기존 노드의 앞링크에 연결
    node.blink = current # 새 노드의 이전 링크를 현재 노드로 연결
    # node.blink 과정을 수행하지 않아서 문제가 발생
    
def printNodes(start, direction):
    # 첫 번째 노드
    current = start
    if current == None:
        return
    # 역순 출력을 위한 마지막 노드 탐방
    last = current
    while last.flink != None:
        last = last.flink
        
    if direction == 1:
        print(current.data, end=' ')
        while current.flink != None:
            current = current.flink
            print(current.data, end=' ')
        print()
    elif direction == 2:
        print(last.data, end=' ')
        while last.blink != None:
            last = last.blink
            print(last.data, end=' ')
        print()
        
# 전역변수
dataArray = ['다현', '정연', '쯔위', '사나', '지효']
pre, head, current = None, None, None

# 메인 함수 부분
if __name__ == '__main__':
    for data in dataArray:
        makeDoublyLinkedList(data)
    
    # 이중 연결 리스트 검증
    #print(head.flink.data)
    #print(head.flink.blink.data)
    
    print('정방향 --> ',end='')
    printNodes(head, 1)
    
    print('역방향 --> ',end='')
    printNodes(head, 2)