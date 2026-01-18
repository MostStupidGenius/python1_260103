# part3_function_practice.py
# 함수 정의 실습해보기

# 1. add라는 함수를 만드는데 매개변수로 num1과 num2를 전달받는다.
def add(num1, num2):
    # 두 값을 더한 결과를 result 변수에 담는다.
    result = num1 + num2
    # result 변수의 값을 return을 이용해 반환한다.
    return result

# 2. sub라는 함수를 만드는데 매개변수로 num1과 num2를 전달받는다.
def sub(num1, num2):
    # num1에서 num2를 뺀 결과를 result 변수에 담는다.
    result = num1 - num2
    # result 변수의 값을 return을 이용해 반환한다.
    return result

# 3. multi라는 함수를 만드는데 매개변수로 num1과 num2를 전달받는다.
def multi(num1, num2):
    # num1에서 num2를 곱한 결과를 result 변수에 담는다.
    result = num1 * num2
    # result 변수의 값을 return을 이용해 반환한다.
    return result

# 4. divide라는 함수를 만드는데 매개변수로 num1과 num2를 전달받는다.
def divide(num1, num2):
    # num1에서 num2를 나눈 결과를 result 변수에 담는다.
    # result = num1 / num2
    # result 변수의 값을 return을 이용해 반환한다.
    # return result
    # 4-1. 도전과제
    # 입력받은 num2의 값이 0인 경우, 0이라는 값을 반환한다.
    if num2 == 0: return 0
    # result = num1 / num2
    # return result
    return num1 / num2

# 4-2. return만 써서 한 줄로 값 반환하기
def one_line_divide(num1, num2):
    return 0 if num2 == 0 else num1 / num2


if __name__ == "__main__":
    # 실습 결과 확인하는 방법
    # - 함수를 만든다.
    # - 해당 함수를 사용하는 아래 코드를 주석 해제한다.
    # - 실행한다.

    # 1. add라는 함수 사용해보기
    print(add(3, 8)) # 11
    # 2. sub라는 뺄셈 함수
    # print(sub(10, 3)) # 7
    # 3. multi라는 곱셈 함수
    # print(multi(3, 4)) # 12
    # 4. divide라는 나눗셈 함수
    # print(divide(10, 3)) # 3.333..
    pass