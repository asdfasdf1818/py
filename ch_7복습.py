# 선형 큐
"""
class SequencialQueue(object):
    def __init__(self, size):
        self.size = size
        self.rear = 0
        self.front = 0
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
    
    # 한번 deQueue할때마다 큐를 한칸씩 앞으로 당기는 함수입니다.
    def Relocation(self):
        for i in range(self.front + 1, self.size):
            self.squeue[i - 1] = self.squeue[i]
            self.squeue[i] = None
        self.front -= 1
        self.rear -= 1
        
    def __str__(self):
        return str(self.squeue[0:self.size])
"""
# 원형 큐
class CircularQueue(object):
    def __init__(self, size):
        self.size = size
        self.rear = 0
        self.front = 0
        self.cqueue = [None for _ in range(self.size)]

    def isQueueFull(self):
        return (self.rear + 1) % self.size == self.front
    
    def isQueueEmpty(self):
        return (self.rear == self.front)
    
    def enQueue(self, insertData):
        if self.isQueueFull():
            print('원형 큐가 포화 상태입니다.')
            return
        self.rear = (self.rear + 1) % self.size
        self.cqueue[self.rear] = insertData
        
    def deQueue(self):
        if self.isQueueEmpty():
            print('원형 큐가 공백 상태입니다.')
            return None
        self.front = (self.front + 1) % self.size
        returnData = self.cqueue[self.front]
        self.cqueue[self.front] = None
        return returnData
    
    def __str__(self):
        return str(self.cqueue[0:self.size])

# 메인함수
if __name__ == '__main__':
    size = int(input('원형 큐의 크기를 입력 : '))
    queue1 = CircularQueue(size)
    select = -1
    
    while True:
        select = int(input('\n원형 큐 작업 (1.추가/2.추출/3.종료) --> '))
        if select == 1:
            in_data = input('추가할 데이터 입력 : ')
            queue1.enQueue(in_data)
            print('현재 큐 상태 :', queue1)
            
        elif select == 2:
            out_data = queue1.deQueue()
            print(f'추출된 데이터 --> {out_data}')
            print('현재 큐 상태 :', queue1)
            
        elif select == 3:
            break
        
        else:
            print('올바르지 않은 작업 번호입니다.')
            break