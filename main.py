from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse

from src import function
from src.message import Message

# 앱(서버) 객체 생성
app = FastAPI()


@app.get("/")
def root() -> RedirectResponse:
    # 리다이렉트
    # 브라우저에게 /index.html로 이동하라고 응답 (기본 307)
    return RedirectResponse(url="/index.html")


@app.get("/index.html")
def index() -> FileResponse:
    # HTML 파일을 그대로 응답 (Content-Type: text/html)
    return FileResponse(Path("static/") / "index.html")


@app.post("/api/sendMessage")
def send_message(msg: Message):
    if function.send_to_db("real_table", msg.text):
        print(f"DB 전송 성공\n메시지: {msg.text}")
    else:
        print("DB 전송 실패")

    return {
        "received": msg.text,
        "reply": f"서버가 받은 메시지: {msg.text}",
    }
