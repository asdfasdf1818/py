# 선형리스트

# 함수 선언 부분
def add_data(arr, addData):
    arr.append(None)
    Len = len(arr) - 1
    arr[Len] = addData
    
def insert_data(arr, position, insertData):
    arr.append(None)
    Len = len(arr)
    
    for i in range(Len - 1, position, -1):
        arr[i] = arr[i - 1]
        arr[i - 1] = None
    
    arr[position] = insertData
    
def delete_data(arr, position):
    Len = len(arr)
    arr[position] = None
    
    for i in range(position + 1, Len):
        arr[i - 1] = arr[i]
    
    del(arr[Len - 1])
    
        
# 전역변수
arrayData = []

# 메인 함수 부분
if __name__ == '__main__':
    # 데이터 추가
    add_data(arrayData, '호날두')
    print(arrayData)
    add_data(arrayData, '메시')
    print(arrayData)
    add_data(arrayData, '호나우두')
    print(arrayData)
    add_data(arrayData, '아구에로')
    print(arrayData)
    
    # 데이터 삽입
    insert_data(arrayData, 1, '카카')
    print(arrayData)
    insert_data(arrayData, 2, '호나우지뉴')
    print(arrayData)
    
    # 데이터 삭제
    delete_data(arrayData, 0)
    print(arrayData)