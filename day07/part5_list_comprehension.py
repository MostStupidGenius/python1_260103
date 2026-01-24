# part5_list_comprehension.py
# 리스트 컴프리헨션
# 리스트 컴프리헨션은 앞서 배운 map, filter와 list를 하나로 합쳐서
# 특정 규칙에 따라 새로운 리스트를 쉽게 만드는 기능이다.
# 리스트 컴프리헨션은 언뜻 봤을 때 for문을 한 줄로 적고 대괄호[]로 감싸놓은 것으로 보이는 게 특징이다.
# [e for e in list]
# 앞의 e 부분에 해당 임시변수 e를 활용하여 표현식을 작성하면
# 해당 표현식의 결과값으로 이루어진 새로운 리스트를 반환한다.

if __name__ == "__main__":
    my_list = [1, 3, 2, 4]
    new_list = [e for e in my_list] # 있는 그대로 복제한 것과 같다.
    print(new_list) # [1, 3, 2, 4]

    # 앞의 e를 사용하는 부분을 조작하면 요소의 값을 일괄적으로 변경(map)할 수 있다.
    new_list = [e * 2 for e in my_list] # 기존 요소의 값을 두 배로 늘리는 동작을
    # 각 요소마다 수행
    # new_list = list(map(lambda e:e*2, my_list))
    print(new_list) # [2, 6, 4, 8]

    # 리스트 컴프리헨션 내부의 뒤쪽에 if condition을 작성하면
    # 해당 조건을 통과하는 요소만 새 리스트에 담긴다.(filter)
    new_list = [e + 1 for e in my_list if e % 2 == 0]
    print(new_list)
    new_list = list(map(lambda e: e+1, list(filter(lambda e: e%2==0, my_list))))
    print(new_list)
    
    # range로 원하는 숫자 리스트 편하게 만들기
    my_nums = [e**2 for e in range(1, 101, 3) if e % 2 == 0]
    print(my_nums)

    print("="*30)
    print([(e,i) for e in range(10) for i in range(10)])

    print("="*30)
    print([EI+SN+TF+PJ for EI in ["E","I"] for SN in ["S","N"] for TF in ["T", "F"] for PJ in ["P", "J"]])
