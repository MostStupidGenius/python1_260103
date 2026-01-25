# part4_subclass.py
# part3에서 만든 Board 클래스를 모듈로써 임포트하여
# 자식클래스(질문게시판)에 상속해보도록 하자.
from part3_inheritance import Board # 1)
# 해당 파일 전체를 가져오려면
# import part3_inheritance # 2)

# 질문 게시판. Board 부모 클래스를 상속받는다.
class QuestionBoard(Board): # 1)
# class QuestionBoard(part3_inheritance.Board): # 2)
    def __init__(self, title, author, content, thumb_ups:int=0):
        super().__init__(title, author, content) # 부모 클래스의 초기화 메서드를 호출
        self.thumbs = thumb_ups # 부모 클래스에는 없던 속성 추가

    # 부모 클래스에 있던 메서드를 재정의한다 -> override
    def get_info(self):
        # return super().get_info() + " / " + str(self.thumbs)
        return f"{super().get_info()} / {self.thumbs}"

if __name__ == "__main__":
    q_board = QuestionBoard("테스트2", "작성자2", "내용2")
    print(q_board.get_info())
    pass
    