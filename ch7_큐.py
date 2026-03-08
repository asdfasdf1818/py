## section0
'''
터널에 들어간 기차, ATM예금 인출 순서 대기줄과 같은 형태를
큐의 한 형태로 볼 수 있다.
'''

## section1 : 큐의 기본
# 큐의 개념
'''
큐(queue)는 입구(rear)와 출구(front)가 따로 있는 원통 형태이다
스택과 달리 먼저 들어간 데이터가 먼저 나오는 FIFO 구조이다.

리어에서 데이터가 들어오면 프론트에 가장 가까운 데이터 순서대로
추출된다.
'''

# 큐 원리
'''
양쪽이 뚫려 있는 구조이고 한쪽에서는 삽입만, 다른 한쪽에서는 추출만 
진행된다. 삽입을 enQueue(인큐), 추출을 deQueue(데큐)라고 한다.
*실제로는 첫 번째 데이터 파로 앞을 front가 가리켜야한다.
'''

# 데이터 삽입 : enQueue
'''
큐 다섯 칸을 생성한 직후 front와 rear은 각각 -1, -1 이다
큐에 새로운 데이터를 삽입하면 front는 -1, rear은 0이다. (rear += 1)
'큐[리어] == 새로운 데이터' 가 되는 것이다.
'''

# 데이터 추출 : deQueue
'''
맨 왼쪽의 데이터를 꺼내는 과정이다. 
front를 +1 한다.
큐[front] 를 추출한다.

-> rear과 front가 같다면 이건 큐가 공백 상태라는 뜻이겠지.
'''

## section2: 큐의 간단 구현
"""
# 큐 생성
queue = [None for _ in range(5)]
front, rear = -1, -1

# 데이터 삽입 : enQueue
'''
1. rear을 1 증가시킨다
2. queue[rear]에 데이터를 삽입한다.
'''
print('데이터 삽입 과정'.center(13, '-'))
rear += 1
queue[rear] = '호날두'
print('front = {}, rear = {}'.format(front, rear))
print(queue)

rear += 1
queue[rear] = '메시'
print('\nfront = {}, rear = {}'.format(front, rear))
print(queue)

rear += 1
queue[rear] = '카카'
print('\nfront = {}, rear = {}'.format(front, rear))
print(queue)

# 데이터 추출 : deQueue
'''
1. front를 1 증가시킨다
2. queue[front]를 밖으로 추출한다.
3. queue[front]를 None값으로 변경한다.
'''
print()
print('데이터 추출 과정'.center(13, '-'))

front += 1
out = queue[front]
queue[front] = None
print('front = {}, rear = {}'.format(front, rear))
print(queue)
print('추출된 데이터 :', out)

front += 1
out = queue[front]
queue[front] = None
print('\nfront = {}, rear = {}'.format(front, rear))
print(queue)
print('추출된 데이터 :', out)

front += 1
out = queue[front]
queue[front] = None
print('\nfront = {}, rear = {}'.format(front, rear))
print(queue)
print('추출된 데이터 :', out)
# 큐는 모두 None으로 되었고 front와 rear가 같으니 큐가 비어있는 상황이다.
"""

## section3 : 큐의 일반 구현
# 큐 초기화 : size변수의 등장 (큰 큐를 처음 생성할 때 더 쉽게 만들 수 있다.)
"""
size = 5
queue = [None for _ in range(size)]
front = rear = -1

# 데이터 삽입 과정 : enQueue
# 큐가 다 찼는지 확인하는 함수 isFull() -> size - 1 == rear이면 포화
def isFull():
    global queue, front, rear, size
    return size - 1 == rear # 참이면 알아서 True, 거짓이면 알아서 False를 반환한다.

# 큐를 데이터에 삽입하는 함수 enQueue(data)
def enQueue(data):
    global size, queue, rear, front
    if isFull():
        print('큐가 포화 상태입니다.')
        return
    rear += 1
    queue[rear] = data

# 데이터 추출 과정 : deQueue
# 큐가 공백인지 확인하는 함수 isEmpty() -> rear == front이면 공백
def isEmpty():
    global rear, front, size, queue
    return rear == front 

# 큐에서 데이터를 추출하는 함수 : deQueue()
def deQueue():
    global rear, front, queue, size
    if isEmpty():
        print('큐 공백 상태')
        return
    front += 1
    outData = queue[front]
    queue[front] = None
    return outData

def peek():
    global queue, size, rear, front
    if isEmpty():
        print('큐 공백 상태')
        return
    return queue[front + 1]

# 메인 함수 부분
if __name__ == '__main__':
    arrayData = ['호날두', '즐라탄', '비야', '호나우두', '메시']
    
    # 큐 삽입 과정
    print('큐 삽입'.center(8, '#'))
    for data in arrayData:
        enQueue(data)
    print('큐의 상태 :', queue)
    print(f'rear -> {rear}, front -> {front}')
    
    # 큐 추출 과정
    i = 1
    while True:
        print(f'\n## 큐 {i}회 추출 ##')
        out = deQueue()
        if out == None:
            break
        print('-큐의 상태 :', queue)
        print(f'rear -> {rear}, front -> {front}')
        print('-추출된 데이터 :', out)
        fOut = peek()
        print('-현재 front의 값 :', fOut)
        i += 1
"""

# 큐 기능 통합 버전의 개선
'''
deQueue를 하면 앞쪽은 비워지나 다시 사용이 불가능하다
이 문제를 해결하기 위해 데이터가 추출되면 값들을 다같이 한 칸 이동시킨다.

isFull 함수에서
1. 만약 (size - 1 != rear) 이라면 False를 반환 (큐가 다 차지 않음)
2. 만약 (rear == size - 1) and (front == -1) 이라면 True를 반환
3. else: 데이터를 앞으로 당기는 기능 구현

*기본적으로 front는 데이터가 존재하는 곳의 바로 앞에 있고, rear는
마지막 데이터를 가리키고 있음을 인지하자
'''

# 개선 버전의 코드
"""
def isFull():
    global size, queue, front, rear
    if size - 1 != rear:
        return False
    elif (size - 1 == rear) and (front == -1): 
        # rear가 size - 1이지만 front가 -1이 아닌 경우가 바로 큐의 앞부분이 추출된 상태이다.
        # 그 추출된 상태를 배재하기 위해 and 조건으로 front == -1이 있는 것이다.
        return True
    else: # rear은 끝이지만 앞쪽에 여유가 있는 경우 (front != -1인 경우)
        for i in range(front + 1, size): # queue[front] = None인 상태
            queue[i - 1] = queue[i] # queue[front]를 queue[front + 1] (첫 번째 요소)로 변경
            queue[i] = None # 기존 첫번째 요소 자리를 None으로 변경 밑 다음 노드도 이 행동 수행
        # 큐를 당기는 작업 후에는 반드시 front와 rear도 1을 각각 빼주어야 한다.
        front -= 1
        rear -= 1
        return False
            
def isEmpty():
    global size, queue, front, rear
    return rear == front

def enQueue(data):
    global size, queue, front, rear
    if isFull():
        print('큐 포화 상태입니다.')
        return
    rear += 1
    queue[rear] = data
    
def deQueue():
    global size, queue, front, rear
    if isEmpty():
        print('큐가 공백 상태입니다.')
        return
    front += 1
    out = queue[front]
    queue[front] = None
    return out

# 전역변수
size = 5
queue = [None for _ in range(size)]
rear = front = -1

# 메인함수
if __name__ == '__main__':
    soccer = ['호날두', '메시', '비야', '토레스', '네이마르']
    print(' 큐 삽입 과정 '.center(13, '#'))
    for data in soccer:
        enQueue(data)
        print(queue)
        
    print('\n## 큐 초과 검사 ##')
    print('즐라탄을 enQueue 시도한 결과 : ',end='')
    enQueue('즐라탄')
    print('큐 :',queue)
    
    print('\n## 큐 추출 검사 ##')
    out = deQueue()
    print('1번째 추출'.center(8, '-'))
    print('큐 :', queue)
    print('추출된 데이터 -->', out)
    
    out = deQueue()
    print('2번째 추출'.center(8, '-'))
    print('큐 :', queue)
    print('추출된 데이터 -->', out)
    
    out = deQueue()
    print('3번째 추출'.center(8, '-'))
    print('큐 :', queue)
    print('추출된 데이터 -->', out)
    
    out = deQueue()
    print('4번째 추출'.center(8, '-'))
    print('큐 :', queue)
    print('추출된 데이터 -->', out)

    # 기존 큐에서는 불가능했던 데이터 재 삽입 과정을 거쳐본다.    
    print('\n## 데이터 재 삽입 과정 ##')
    print('호날두 삽입')
    enQueue('호날두')
    print('큐 :', queue)
    
    print('\n즐라탄 삽입')
    enQueue('즐라탄')
    print('큐 :', queue)
"""

# OOP 큐 구현
"""
class Queue(object):
    def __init__(self, size):
        self.size = size
        self.front = -1
        self.rear = -1
        self.queue = [None for _ in range(self.size)]
        
    def isQueueFull(self):
        if (self.size - 1) != self.rear:
            return False
        elif (self.size - 1) == self.rear and self.front == -1:
            return True
        else:
            for i in range(self.front + 1, self.size):
                self.queue[i - 1] = self.queue[i]
                self.queue[i] = None
            self.front -= 1
            self.rear -= 1
            return False
        
    def isQueueEmpty(self):
        return self.front == self.rear
    
    def enQueue(self, data):
        if self.isQueueFull():
            print('큐가 포화 상태입니다.')
            return
        self.rear += 1
        self.queue[self.rear] = data 
    
    def deQueue(self):
        if self.isQueueEmpty():
            print('큐가 공백 상태입니다.')
            return
        self.front += 1
        outData = self.queue[self.front]
        self.queue[self.front] = None
        return outData
    
    def peek(self):
        if self.isQueueEmpty():
            print('큐가 공백 상태입니다.')
            return None
        return self.queue[self.front + 1]
    
# 메인 함수 부분
def main():
    # 크기가 5인 큐 생성
    Qsize = int(input('큐의 크기 입력 : '))
    newQ = Queue(Qsize)
    
    for i in range(Qsize):
        inData = input(f'queue[{i}] 의 요소 입력 : ')
        newQ.enQueue(inData)
    
    print('현재 큐 상태 :', newQ.queue)
    
    # 큐 삭제 
    print('\n# 큐 추출 #')
    out = newQ.deQueue()
    print('현재 큐 상태 :', newQ.queue)
    print('추출된 데이터 :', out)
    
    print('\n# 큐 재입력 #')
    indata = input('큐에 삽입할 데이터 입력 : ')
    newQ.enQueue(indata)
    print('현재 큐 상태 :', newQ.queue)

if __name__ == '__main__':
    main()
"""

## section4 : 큐의 응용 : 원형 큐
'''
원형 큐 (Circular Queue) : 큐의 처음과 끝이 이어진 구조이다.

큐의 공간이 많고 큐의 리어가 큐의 크기 - 1과 같은 상황일 때
전부 앞으로 당기는것은 시간적으로 손해가 크다.
따라서 그냥 추가하면 바로 큐의 첫 번째 논리 공간 (queue[0])에 저장되도록 하는 방법이다.
'''

# 원형 큐 원리
"""
# 원형 큐 초기화
size = 5
Cqueue = [None for _ in range(size)]
rear, front = 0, 0 # 순차 큐와는 다르게 rear과 front가 처음부터 0이다.

# 원형 큐가 공백 상태인 경우
if rear == front : return True

# 원형 큐가 포화 상태인 경우
# rear + 1 이 front와 같아지는 경우인데 rear가 순환하면서 초기화 되어야 하기에 크기로 나눈 나머지 값을 사용해야한다.
if (rear + 1) % size == front :
# 원형 큐는 한칸을 반드시 비워두게 된다. front와 rear가 같으면 오히려 공백이라고 판단할 수 있기 때문

# 원형 큐 데이터 삽입
def enQueue(data):
    if (rear + 1) % size == front:
        print('큐 포화 상태')
        return
    rear = (rear + 1) % size
    queue[rear] = data
    
# 원형 큐 데이터 추출
def deQueue():
    if rear == front:
        print('큐 공백 상태')
        return
    front = (front + 1) % size
    out = queue[front]
    queue[front] = None
    return out
"""

# OOP 원형 큐
"""
class CircularQueue(object):
    def __init__(self, size):
        self.size = size
        self.rear = 0
        self.front = 0
        self.circular_queue = [None for _ in range(self.size)]
    
    def isQueueFull(self):
        return (self.rear + 1) % self.size == self.front
            
    def isQueueEmpty(self):
        return self.rear == self.front
    
    def enQueue(self, data):
        if self.isQueueFull():
            print('원형 큐가 포화 상태입니다.')
            return
        self.rear = (self.rear + 1) % self.size
        self.circular_queue[self.rear] = data
        
    def deQueue(self):
        if self.isQueueEmpty():
            print('원형 큐가 공백 상태입니다.')
            return
        self.front = (self.front + 1) % self.size
        out_data = self.circular_queue[self.front]
        self.circular_queue[self.front] = None
        return out_data
    
    def peek(self):
        if self.isQueueEmpty():
            print('원형 큐가 공백 상태입니다.')
            return
        return self.circular_queue[(self.front + 1) % self.size]
    
# 메인 함수 부분
def main():
    # 크기가 5인 원형 큐를 만들었다.
    size_of_queue = int(input('원형 큐의 크기를 입력하세요 : '))
    queue1 = CircularQueue(size_of_queue)
    
    select = input('삽입(I)/추출(E)/확인(V)/종료(X) 중 하나를 선택 --> ')
    
    while select != 'X' and select != 'x':
        
        if select == 'I' or select == 'i':
            insert_data = input('입력할 데이터 --> ')
            queue1.enQueue(insert_data)
            print('큐 상태 :', queue1.circular_queue)
            print(f'front : {queue1.front}, rear = {queue1.rear}')
            
        elif select == 'E' or select == 'e':
            out_data = queue1.deQueue()
            print(f'추출된 데이터 --> {out_data}')
            print(f'큐 상태 : {queue1.circular_queue}')
            print(f'front : {queue1.front}, rear : {queue1.rear}')
            
        elif select == 'V' or select == 'v':
            search_data = queue1.peek()
            print('검색된 데이터 :', search_data)
            print(f'큐 상태 : {queue1.circular_queue}')
            print(f'front : {queue1.front}, rear : {queue1.rear}')
            
        else:
            print('입력이 잘못됨')
            
        select = input('\n삽입(I)/추출(E)/확인(V)/종료(X) 중 하나를 선택 --> ')
    
    print('프로그램 종료'.center(11,'-'))
    
if __name__ == '__main__':
    main()
"""

## Deque: 프론트에 삽입 가능하고 리어에서 추출이 가능한 큐 구조
# add_front -> 프론트에서 데이터를 삽입함
# delete_rear -> 리어에서 데이터를 추출함

class Deque(object):
    def __init__(self, size):
        self.size = size
        self.front = 0
        self.rear = 0
        self.deque = [None for _ in range(self.size)]
        
    def isDequeFull(self):
        return self.rear == self.size - 1
    
    def isDequeEmpty(self):
        return self.front == self.rear
    
    def enQueue(self, insertData):
        if self.isDequeFull():
            print('덱이 포화 상태입니다.')
            return
        self.rear += 1
        self.deque[self.rear] = insertData
        
    def deQueue(self):
        if self.isDequeEmpty():
            print('덱이 공백 상태입니다.')
            return None
        self.front += 1
        returnData = self.deque[self.front]
        self.deque[self.front] = None
        return returnData
    
    def add_front(self, insertData):
        if self.front <= 0:
            print('프론트가 차있어 프론트에 삽입이 불가합니다.')
            return
        self.deque[self.front] = insertData
        self.front -= 1
        
    def delete_rear(self):
        if self.isDequeEmpty():
            print('덱이 공백 상태입니다.')
            return
        returnData = self.deque[self.rear]
        self.deque[self.rear] = None
        self.rear -= 1
        return returnData
    
    def peek(self):
        if self.isDequeEmpty():
            print('덱이 공백 상태입니다.')
            return None
        return self.deque[self.front]
    
def main():
    # 크기가 5인 덱를 만들었다.
    size_of_deque = int(input('덱의 크기를 입력하세요 : '))
    deque1 = Deque(size_of_deque)
    
    select = input('삽입(I)/추출(E)/확인(V)/종료(X) 중 하나를 선택 --> ')
    
    while select != 'X' and select != 'x':
        
        if select == 'I' or select == 'i':
            which = input('리어(R)/프론트(F) --> ')
            if which == 'R' or which == 'r':
                insert_data = input('입력할 데이터 --> ')
                deque1.enQueue(insert_data)
                print('덱 상태 :', deque1.deque)
                print(f'front : {deque1.front}, rear = {deque1.rear}')
            elif which == 'F' or which == 'f':
                insert_data = input('입력할 데이터 --> ')
                deque1.add_front(insert_data)
                print(f'덱 상태 : {deque1.deque}')
                print(f'front : {deque1.front}, rear = {deque1.rear}')
            else:
                print('올바른 삽입 위치가 아님')
                continue
            
        elif select == 'E' or select == 'e':
            which = input('리어(R)/프론트(F) --> ')
            if which == 'R' or which == 'r':
                out_data = deque1.delete_rear()
                print(f'추출된 데이터 --> {out_data}')
                print(f'큐 상태 : {deque1.deque}')
                print(f'front : {deque1.front}, rear : {deque1.rear}')
            elif which == 'F' or which == 'f':
                out_data = deque1.deQueue()
                print(f'추출된 데이터 --> {out_data}')
                print(f'큐 상태 : {deque1.deque}')
                print(f'front : {deque1.front}, rear : {deque1.rear}')
            else:
                print('올바른 추출 위치가 아님')
                continue
            
        elif select == 'V' or select == 'v':
            search_data = deque1.peek()
            print('검색된 데이터 :', search_data)
            print(f'큐 상태 : {deque1.deque}')
            print(f'front : {deque1.front}, rear : {deque1.rear}')
            
        else:
            print('입력이 잘못됨')
            
        select = input('\n삽입(I)/추출(E)/확인(V)/종료(X) 중 하나를 선택 --> ')
    
    print('프로그램 종료'.center(11,'-'))
    
if __name__ == '__main__':
    main()