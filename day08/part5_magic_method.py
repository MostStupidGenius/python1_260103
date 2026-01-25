# part5_magic_method.py
# 매직 메서드
# 매직 메서드란, 단순한 함수로는 구현할 수 없는
# 특수한 기능을 미리 만들어놓은 그러한 메서드를 가리킨다.
# 객체 생성/소멸, 연산자 오버라이드, 문자열 표현을 위한 메서드 등이 있다.

# 좌표 클래스
# (1, 2), (3, 4)와 같이 두 개의 값을 한 쌍으로 하여
# x, y 좌표를 저장하는 클래스
# 이때, 각 객체를 더하거나 빼면 좌표의 x, y간에 연산을 하여 새로운 좌표를 반환한다.
class Coordinator():
    def __init__(self, x:int, y:int):
        self.x = x
        self.y = y
    
    # 객체 소멸 시 실행할 코드 작성
    def __del__(self):
        # print(f"({self.x}, {self.y}) 소멸")
        print(f"{self} 소멸")

    # 문자열 표현
    # 문자열을 반환하는 메서드
    # str() 함수에 인자로 전달될 때 호출된다.
    def __str__(self) -> str:
        return f"Coordinator({self.x}, {self.y})"

    # 객체간의 덧셈 연산
    # 각 객체의 x끼리 덧셈하고, 각 y끼리 덧셈하여 새로운 Coordinator 객체를 생성하며
    # x합, y합을 세팅하여 생성, 반환한다.
    def __add__(self, other):
        return Coordinator(self.x + other.x, self.y + other.y)

if __name__ == "__main__":
    co = Coordinator(3, 4)
    co2 = Coordinator(1, 2)
    print(co)

    # 두 객체의 덧셈
    print(co + co2) # Coordinator(4, 6)
    print("접근할 수 없는 객체는 즉각 소멸된다.")

    del co

    # 매직 메서드는 직접 호출하는 것을 삼가야 한다.