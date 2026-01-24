# part2_map.py
# 함수형 프로그래밍의 기본을 다지는 함수로 아래 세 가지가 있다.
# 1. map(함수, 시퀀스)
# map 함수는 전달받은 함수에 전달받은 시퀀스 요소를 하나씩 사용하여
# 그 결과를 새로운 시퀀스에 담아서 반환한다.
# 이때 결과 시퀀스의 길이는 원본 시퀀스의 길이와 동일하다
# 주 사용처: 시퀀스의 요소값을 다른 타입으로 형변환 할 때 사용된다.
# 시퀀스 요소의 타입이 숫자일 때, 일괄적인 계산 결과를 새로운 시퀀스로 만들 때


if __name__ == "__main__":
    origin_seq = list(range(10)) # 0~9 -> list
    print(origin_seq)

    # 원본 시퀀스의 각각의 요소 값에 10을 더한 값을 요소로 하는
    # 새로운 시퀀스 생성
    lambda_seq = map(lambda x: x * 10, origin_seq)
    print(list(lambda_seq))

    # 각 요소의 타입을 특정 타입으로 일괄변경
    str_list = ["1", "3", "11", "31", 31]
    print(str_list)
    
    # 정수로 이루어진 문자열을 전부 정수로 변환
    # 실무적으로도 많이 쓰이는 map 사용법
    int_list = list(  map(int, str_list)  )
    print(int_list)
    pass