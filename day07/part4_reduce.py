# part4_reduce.py
# reduce 함수
# 이 함수는 이전의 map, filter와 다르게 특이하게 동작한다.
# 이전 함수의 결과값을 첫번째 인수로 전달하고 두번째 인수는 시퀀스로부터 받아온다.
# 첫 실행에만 첫번째 인수를 시퀀스로부터 받아온다.
# reduce 함수의 실행결과 값은 반드시 하나만 나오게 된다.
# 이 함수는 기본내장 함수가 아니기 때문에 임포트를 해와야 한다.
from functools import reduce


if __name__ == "__main__":
    # reduce(함수, 시퀀스)
    # 이때 함수는 두 개의 매개변수를 전달받아야 하며,
    # 그 결과값은 하나여야 한다.
    origin_list = list(range(10))
    # 모든 요소를 더하는 예시
    # 결과값이 하나이므로 이전의 map, filter와 다르게 list로 감쌀 필요가 없다.
    sum_list = reduce(lambda a, b: a+b, origin_list)
    print(sum_list)