# part1_class.py
# 클래스(class) 기초
# 클래스란, 객체를 만들기 위한 설계도, 템플릿, 양식 등을 가리킨다.
# 클래스 자체로는 무언가를 할 수 없고, 객체를 만들어서 객체로 동작을 할 수 있다.
# class 클래스명():으로 클래스를 만들 수 있다.
# 이때, 클래스명은 반드시 첫글자를 대문자로 시작해야 한다.

# Person 클래스를 만들어서 이름, 나이 등을 설정해보자.
class Person():
    # 해당 양식을 사용하기 위해 필요한 정보를 받아서 세팅하는 역할의 메서드(함수)
    # def __init__(self): 초기화(initialize)를 위한 메서드
    def __init__(self, name:str, age:int):
        print("init 실행")
        print(f"name: {name}, age: {age}")
        # self라는 예약어에 마침표(하위접근연산자)를 찍고 변수명을 작성하면
        # 해당 객체에 소속된 속성(변수)을 만들 수 있다.
        # 초기화 함수로 전달받은 값들을 이러한 속성에 저장하여 반복적으로 사용할 수 있다.
        self.name = name
        self.age = age
        # self.변수명은 꼭 전달받은 변수명과 같지 않아도 된다.
        pass
    pass

if __name__ == "__main__":
    # 객체 생성
    # 객체는 해당 클래스 이름과 함께 소괄호()를 사용하면 __init__ 함수가 호출되어
    # 객체 정보를 반환한다.
    hong = Person("홍길동", 20)
    lee = Person("이순신", 30)

    # self.name에 전달받은 name을 저장한 뒤 self에 해당하는 객체에
    # 마침표와 함께 속성명(name)을 작성하면 해당 변수에 접근할 수 있다.
    print(hong.name) # "홍길동"
    print(lee.name)  # "이순신"
    print(hong.age) # 20
    print(lee.age) # 30

    # 두 객체는 하나의 클래스를 뿌리로 두고 만들어진 객체다.
    # 때문에 같은 속성명을 공유하고 있다.
    # 이를 이용해 리스트와 같은 시퀀스에 같이 넣고 일괄적으로 반복처리할 수 있다.
    for p in [hong, lee]:
        print(p.name) # 각 객체의 이름을 출력
        print(p.age)  # 각 객체의 나이를 출력
