# part2_student_class.py
# 학생 클래스를 만들어서
# 클래스 변수로, 생성되는 학생마다 번호를 부여하고
# 점수를 객체 변수(속성)로 저장하여
# 각 객체의 평균점수를 산출하는 메서드(함수)를 만들어보자.

class Student():
    # 클래스 변수. 모든 객체가 공유하는 변수.
    # 객체가 생성될 때마다 1씩 증가하는 변수를 만들어서
    # 이를 번호로 부여하자
    last_num = 0

    # 학생 이름, 점수를 튜플 형태로 3개의 정수 전달받기
    def __init__(self, name:str, scores:tuple[int]=(0,0,0)):
        # 전달받은 이름을 self.name에 저장
        self.name = name
        self.scores = scores

        # last_num은 클래스 변수로써 모든 객체가 공유하는 변수이기 때문에
        # __init__함수가 종료되더라도 유지된다.
        # 그래서 self.std_num을 부여하기 전에 1을 증가시키면
        # 매 객체를 생성할 때마다 1씩 증가하여 고유한 숫자를 부여할 수 있다.
        Student.last_num += 1 # 1 증가
        # 클래스 변수에 접근할 때에는 반드시 앞쪽에 '클래스명.'으로 해당 클래스변수에 접근해야 한다.
        self.std_num = Student.last_num # 그 값을 저장

    # 1. 모든 점수가 0점이면 False를 반환하는 validator 메서드
    def has_exam(self) -> bool:
        # 시험을 봤으면(점수가 있으면) True 반환,
        # 점수가 전부 0점이면 False반환

        # 구현 계획
        # 1. 점수가 담긴 self.scores를 set() 자료구조로 바꾼다(중복제거)
        # 2. 중복제거된 set의 요소 개수를 구한다 -> 1개면 0, 0, 0일 가능성 있음
        # 3. set의 요소 값을 확인 -> 0이면 모든 요소가 0이라는 결론에 도달 -> False 반환
        
        score_set = set(self.scores) # 중복제거
        # 만약에 셋 요소의 개수가 1개 초과라면 -> True 반환
        if len(score_set) > 1: return True

        # 만약에 요소의 값이 0이라면 return False
        # 0이 아니면 return True
        
        # 0은 bool 타입으로 변경했을 때 False로 취급되고
        # 그 외의 값은 True로 취급된다.
        # 즉, score_set.pop()으로 반환된 요소값 하나를 bool 타입으로 변경하여 반환하면
        # 끝난다.
        return bool(score_set.pop())

    # 2. self.scores의 총합을 구하여 반환하는 메서드
    # 1.의 validator를 이용하여 모든 점수가 0점이면 바로 0점 반환 + 총합을 구할 수 없습니다 출력
    def sum_scores(self):
        # has_exam 함수의 결과에 따라서
        # False인 경우, "총합을 구할 수 없습니다"를 출력
        if not self.has_exam():
            print("총합을 구할 수 없습니다")
        return sum(self.scores)
    
    # 3. self.scores의 총합 메서드를 활용하여 평균 점수를 구하여 반환하는 메서드
    # 1. validator를 이용하여 모든 점수가 0점이면 평균 점수를 구할 수 없습니다 출력
    def avg_scores(self):
        if not self.has_exam():
            print("평균을 구할 수 없습니다")
        # 점수총합을 점수과목의 개수로 나눈 값을 반환
        return self.sum_scores() / len(self.scores)

if __name__ == "__main__":
    hong = Student("홍길동")
    lee = Student("이순신", (75, 85, 70))
    kim = Student("김유신", (75, 75, 75))

    print(f"hong_num : {hong.std_num}")
    print(f"lee_num : {lee.std_num}")

    print(hong.has_exam()) # 0, 0, 0 -> False
    print(lee.has_exam()) # 75,... -> True
    print(kim.has_exam()) # 75,... -> True

    students = [hong, lee, kim]
    # 일괄처리
    for std in students:
        # print(std.sum_scores())
        print(std.avg_scores())

