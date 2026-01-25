# part3_inheritance.py
# 부모 클래스를 정의

class Board():
    def __init__(self, title:str, author:str, content:str):
        self.title = title
        self.author = author
        self.content = content

    def get_info(self):
        return f"{self.title} / {self.author} / {self.content}"
    
if __name__ == "__main__":
    board = Board("test1", "작성자1", "내용1")
    print(board.get_info())
    pass