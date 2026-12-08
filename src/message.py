from pydantic import BaseModel


# 요청 데이터의 형식 정의
# FastAPI <--> 웹
class Message(BaseModel):
    text: str
