# part6_make_func_sum.py
# 내장 함수 sum 만들어보기
# - 타입힌트
# + 매개변수 기본값 세팅하기
# + 함수 설명문 추가하기
# + 매개변수를 이름없이 받아오기

# 내장함수 sum이라는 이름으로 함수를 덮어쓰기 해보자.
def sum(iter:list=[]) -> int|float      : # 이전에 정의된 함수명을 사용하면 이전 함수는 잊고 이 함수가 대신 사용된다.
    # iter라는 매개변수에 리스트와 같은 이터러블 객체를 전달받을 것이다
    # 이 요소들을 모두 뽑아서 전부 더한 뒤 그 결과값 하나를 반환한다.
    # 이때 반환되는 값은 int 혹은 float일 것이다.

    # 만약에 들어온 리스트에 요소가 없다면? -> 0
    if len(iter) == 0 and isinstance(iter, list): return 0

    # 정상적인 리스트라면 각 요소를 더한 결과값을 담을 변수를 만들어야 한다.
    result = 0

    # for문을 이용하여 모든 요소를 result에 덧셈한다.
    for e in iter:
        result += e
    return result

# 함수 설명문 추가하기
# len() 함수 구현해보기
def len(iter:list|str, is_str:bool=False) -> int:
    """
    len의 Docstring\n
    docstring은 해당 함수를 사용하는 위치에서 마우스를 올렸을 때 설명이 나오는 부분이다.
    이를 이용해서 함수 사용법, 매개변수의 종류와 요구하는 값 등을 설명할 수 있다.
    :param iter: 요소의 개수를 알고 싶은 이터러블 객체
    :type iter: list
    :return: 이터러블 객체의 길이(정수)
    :rtype: int
    """
    result = 0
    for _ in iter:
        result += 1
    return result

# *args
# 변수명 앞에 *을 하나 붙이면 여러값을 연달아 받을 수 있다. -> positional argument
# 때문에 이름이 있는 매개변수들은 반드시 매개변수명=인수 와 같은 형식으로 값을 전달해주어야 한다.
def print_(*args, sep=", ", end="&"):
    # *args와 같이 전달받은 매개변수는 여러값을 하나의 tuple로 패킹하여 취급한다.
    # 그래서 전달받은 args를 그대로 출력해보면
    print(args) # (값1, 값2,...)와 같이 출력된다.
    print(type(args))
    print(*args, sep=sep, end=end)

# 여러값을 매개변수명 없이 받는 것이 *args였다면,
# 없는 매개변수명으로도 받을 수 있는 매개변수방식은 **keywords이다.

if __name__ == "__main__":
    print(sum([10, 12]))
    print(sum())
    isinstance(1, int) # positional argument
    # 순차적으로 값만 전달하면 위치에 따라 매개변수에 할당된다.

    # 매개변수=값 와 같은 방식으로 인수를 전달하면 특정 매개변수명으로 해당 값을 전달할 수 있다.
    length = len(is_str=False, iter=[1, 3, 1, 2, 3])
    print(length)

    print_("hello", "world")
    print_("hello", "world")