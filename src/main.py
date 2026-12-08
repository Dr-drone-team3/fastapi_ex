from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse

# 앱(서버) 객체 생성
app = FastAPI(title="Hello 실습")


@app.get("/")
def root():
    # 브라우저에게 /index.html로 이동하라고 응답 (기본 307)
    return RedirectResponse(url="/index.html")


@app.get("/index.html")
def index():
    # HTML 파일을 그대로 응답 (Content-Type: text/html)
    return FileResponse(Path("static/") / "index.html")
