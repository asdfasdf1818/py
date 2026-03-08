## 응용예제 1 : 유명 맛집의 대기줄 구현
# 대기줄이 꽉 차면 더 이상 손님을 받지 않는다.
# 맨 앞쪽 손님이 들어가면 줄을 재배치한다.
"""
# 큐 클래스
class Queue(object):
    def __init__(self, size):
        self.size = size
        self.rear = -1
        self.front = -1
        self.queue = [None for _ in range(self.size)]

    # 공백 검사 함수
    def isQueueEmpty(self):
        return self.rear == self.front

    # 포화 검사 함수
    def isQueueFull(self):
        return self.rear == self.size - 1

    # 줄 리셋 함수
    def ResetLines(self): # 한번 deQueue할 때 마다 한번씩 실행되면 된다.
        for i in range(self.front + 1, self.size):
            self.queue[i - 1] = self.queue[i]
            self.queue[i] = None
        self.front -= 1
        self.rear -= 1

    # 큐 삽입
    def enQueue(self, data):
        if self.isQueueFull():
            print('대기줄이 꽉 찼습니다.')
            return
        self.rear += 1
        self.queue[self.rear] = data

    # 큐 추출 -> 추출 후 즉시 재배치가 이루어져야 함
    def deQueue(self):
        if self.isQueueEmpty():
            print('식당 영업 종료!')
            return None
        self.front += 1
        out_data = self.queue[self.front] 
        self.queue[self.front] = None
        self.ResetLines() # 줄 재배치 함수 -> deQueue한번당 ResetLines도 한번씩 실행
        return out_data

# 메인함수
def main():
    qSize = int(input('큐의 크기 입력 : '))
    myQueue = Queue(qSize)

    dataArr = ['호날두', '즐라탄', '카카', '호나우두', '메시']
    for data in dataArr:
        myQueue.enQueue(data)

    print('대기 줄 상태 :', myQueue.queue)

    for _ in range(myQueue.rear + 1):
        print(myQueue.deQueue(),'님 식당에 들어감')
        print('대기 줄 상태 :', myQueue.queue)

    final_check = myQueue.deQueue()
    print('반환값 :', final_check)
if __name__ == '__main__':
    main()
"""

## 응용예제 2 : 대기 시간을 확인하는 프로그램, 원형 큐 구현

# 원형 큐 객체
class CircularQueue(object):
    
    total_time = 0 # 총 대기 시간을 저장할 클래스 변수
    
    def __init__(self, size):
        self.size = size
        self.rear = 0
        self.front = 0
        self.cQueue = [None for _ in range(self.size)]
        
        
    def isQueueFull(self):
        return (self.rear + 1) % self.size == self.front
    
    def isQueueEmpty(self):
        return self.rear == self.front
    
    def Relocation(self):
        for i in range(self.front + 1, self.size):
            self.cQueue[i - 1] = self.cQueue[i]
            self.cQueue[i] = None
        self.front -= 1
        self.rear -= 1
        
    def enQueue(self, insert_data):
        if self.isQueueFull():
            print('원형 큐가 포화 상태입니다.')
            return
        self.rear = (self.rear + 1) % self.size
        self.cQueue[self.rear] = insert_data
        self.Calc_Time(insert_data[1])
        
    def deQueue(self):
        if self.isQueueEmpty():
            print('원형 큐가 공백 상태입니다.')
            return None
        self.front = (self.front + 1) % self.size
        out_data = self.cQueue[self.front]
        self.cQueue[self.front] = None
        self.Relocation() # 한번 옮길 때 마다 재배치도 수행하기
        return out_data
    
    def peek(self):
        if self.isQueueEmpty():
            print('원형 큐가 공백 상태입니다.')
            return None
        return self.cQueue[self.front + 1]
    
    def Calc_Time(self, wTime):
        CircularQueue.total_time += wTime
        return CircularQueue.total_time
        
    
# 메인함수
def main():
    wait_call = [('사용', 9), ('고장', 3), ('환불', 4),\
                 ('환불', 4),('고장', 3)]
    queue = CircularQueue(len(wait_call) + 1)
    
    print(f'귀하의 대기 시간은 {queue.total_time}분 입니다.')
    print(f'현재 대기 콜 -> {queue.cQueue}')
    print()
    for call in wait_call:
        queue.enQueue(call)
        print(f'귀하의 대기 예상 시간은 {queue.total_time}분 입니다.')
        print('현재 대기 콜 ->', queue.cQueue)
        print()
        
    print('최종 대기 콜 ->', queue.cQueue)
    print('프로그램 종료')
    
if __name__ == '__main__':
    main()