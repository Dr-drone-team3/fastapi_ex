from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse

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
