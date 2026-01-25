# part6_file_handling.py
# 파일 처리와 예외 처리
# 파일 처리란, 파이썬 코드를 이용하여 텍스트 파일, 미디어 파일 등을 생성하고 수정할 수 있게
# 객체로 파일 가져와 처리하는 것을 가리킨다.

if __name__ == "__main__":
    # 파일을 가져올 때에는 그 모드(mode)에 따라 할 수 있는 동작이 제한된다.
    # 파일을 다루는 모드는 크게 3가지이다.
    # 1. r: read. 파일을 읽기만 할 수 있다.
    # 2. w: write. 파일을 새로 쓰기만 할 수 있다.(덮어쓰기)
    #   해당 이름의 파일이 없으면 새로 생성하며, 파일이 있으면 내용을 삭제하고
    #   처음부터 다시 쓴다.(덮어쓰기)
    # 3. a: append. 이어쓰기.
    #   해당 이름의 파일이 없으면 새로 생성
    #   파일이 있는 경우, 해당 내용에 이어서 작성된다.
    # 그외 모드 b: 바이너리(binary) 모드. 이미지, 영상, 음성 등의 텍스트로 나타낼 수 없는
    #   그런 파일을 다루는 목적으로 사용된다.

    file_name = "test1.txt"
    # 파일 쓰기 w
    # open(파일경로, 모드)
    file = open(file_name, "w", encoding="UTF-8")
    file.write("첫번째줄\n두번째줄")

    # 항상 파일 객체를 열었으면 반드시 마지막에 닫아주어야 한다.
    file.close()
    pass
    encoding = "UTF-8"
    file = open(file_name, "r", encoding=encoding)
    text = file.read()
    print(text)
    file.close()

    # 한 줄씩 읽어오기
    file = open(file_name, "r", encoding=encoding)
    texts = file.readlines()
    for t in texts:
        print("=")
        print(t)
    file.close()

    file = open(file_name, "a", encoding=encoding, newline="\n")
    file.writelines(["세번째줄\n", "네번째줄\n"])
    file.write("마지막줄")
    file.close()