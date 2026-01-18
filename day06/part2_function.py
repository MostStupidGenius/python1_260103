# part2_function.py
# 함수(function)
# 함수란 요구사항에 따라 사용자가 원하는 내용으로 어떠한 기능을 미리 작성해두는
# 코드 블록 덩어리다.
# 이러한 함수는 잘 만들어진 부품처럼 필요할 때마다 
# 그 함수명만으로 쉽게 가져다 쓸 수 있다(호출).
# 함수를 실행하는 데 필요한 값이나 데이터는 '매개변수(parameter)'라는 것을 통해
# 전달되며 함수 안에서 이 매개변수들을 활용하여 동작을 수행한다.
# 함수를 사용한 결과, 어떤 값을 되돌려주어야 하는 경우, return 뒤에
# 반환하고자 하는 값을 작성하면 함수를 사용한 위치에 그 값을 되돌려줄 수 있다.

# 함수 정의하기(define)
# 함수는 def 뒤에 함수명을 작성하여 정의할 수 있다.
# 함수명 뒤에서 소괄호 안에 매개변수를 설정할 수 있다.
def add(num1, num2): # 매개변수는 반점,을 이용하여 구분할 수 있다.
    # 이 함수는 외부에서 전달받은 두 개의 값을 더한 뒤
    # 함수를 사용한 위치에 그 합한 값을 되돌려준다.
    # 결과값을 담을 변수
    result = num1 + num2
    # 되돌려주려면 return을 작성한 뒤 반환할 값을 적는다.
    return result
    # 함수는 return을 만나는 순간 실행이 종료되기 때문에
    # return 아래의 함수 내부 코드는 더 이상 실행되지 않는다.
    # 이전에 배운 continue, break와 비슷하다.
    pass 

# 함수는 크게 4가지로 분류될 수 있다.
# 1. 매개변수가 O, X
# 2. return O, X

# 1. 매개변수X, 반환값X
def print_my_name():
    print("이준상")
    pass

# 2. 매개변수O, 반환값X
# 전달된 값을 매개변수에 임시저장하여 함수 안에서만 사용한 뒤 변수는 소멸한다.
# 이러한 함수 내의 매개변수나 함수 안에서 만든 변수는 "지역변수"라고 부른다.
def print_name(name):
    # 외부에서 전달된 값이 name변수에 저장될 것이라고 예상하면서
    # 코드를 작성한다.
    print(f"{name}님 안녕하세요")
    pass

# 3. 매개변수X, 반환값O
# 전달받는 값은 없지만 함수가 사용된 위치에 대입, 치환될 값을 반환하는 함수
def get_my_name():
    my_name = "홍길동"
    return my_name

# 매개변수O, 반환값O
# 성 문자열과 이름 문자열을 전달받아서 하나로 합친 문자열을 반환하는 함수
def make_full_name(last_name, first_name):
    result = f"{last_name} {first_name}"
    return result

if __name__ == "__main__":
    # 위에서 정의한 함수를 여기서 사용한다.
    # 함수의 사용은 `함수명()`와 같이 사용한다.
    result_outer = add(3, 2)
    """
    num1 = 3
    num2 = 2
    result = num1 + num2
    return result
    ...
    result_outer = result
    """
    print(result_outer) # 5

    # 매개변수X, 반환값X
    # 내부에서 특정값을 출력만 하는 함수 사용
    print_my_name() # 소괄호를 사용하면 함수를 사용한 것이다.

    # 매개변수O, 반환값X
    # 외부(현재 이 위치)에서 전달된 값을 특정 형태로 바꾼 뒤 출력하는 함수 사용
    print_name("이준상")
    print_name("이준상1")
    print_name("이준상2")
    print_name("이준상3")

    # 매개변수X, 반환값O
    name = get_my_name()
    print(name)

    # 매개변수O, 반환값O
    name = make_full_name("이", "준상")
    print(name)
