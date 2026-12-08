from pydantic import BaseModel


# 요청 데이터의 형식 정의 클래스
# FastAPI <--> 웹
class Message(BaseModel):
    text: str
