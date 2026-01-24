# part3_filter.py
# filter 함수
# filter 함수는 결과값이 True 혹은 False로 나오는 함수를 인자로 전달하여
# 원본 시퀀스의 요소를 해당 함수에 넣었을 때, 그 결과값이 True이면
# 새로운 시퀀스에 편입하고, False이면 건너뛰는 동작을 수행한다.
# 그 결과 조건을 만족하는 요소들만으로 이루어진 시퀀스가 새로 생성된다.
# 이때 새로운 시퀀스의 길이는 원본 시퀀스의 길이보다 작을 수 있다.
# filter(함수, 시퀀스)

# 짝수인지 여부를 반환하는 필터용 함수 만들기
def is_even(num:int): # 타입 힌트: 형식 검사이며, 함수 호출하는 쪽에게
    # 해당 매개변수에 전달할 값은 해당 타입임을 알리는 용도다.
    return num % 2 == 0 # 짝수면 True 반환

if __name__ == "__main__":
    origin_list = list(range(100)) # [0~99]
    # 3으로 나눴을 때 나머지가 0인(3의 배수인 숫자) 요소를 가져와보자.
    is_3 = lambda e: e % 3 == 0
    list_3 = list(  filter(is_3, origin_list)  )
    print(list_3)
    
    # 위에서 정의한 is_even 함수를 filter 함수에 전달하여 짝수를 걸러내보자.
    list_2 = list(  filter(is_even, origin_list)  )
    print(list_2)