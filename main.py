from fastapi import FastAPI
from config import info, routes
from fastapi.staticfiles import StaticFiles
# 정적 파일 설정.
# html 추가 후. 
# from fastapi.staticfiles import 
# app.mount("/", StaticFiles(directory="static",html=True), name="static")
# 모르겠으면 fastapi 홈페이지 들어가 서 정적 파일 탭을 확인.
# PUT , DELETE 는 자바 스크립트에서 가능.
app = FastAPI(**info.api_config)
for route in routes.ctrs:
  app.include_router(**route)

app.mount("/", StaticFiles(directory="static",html=True), name="static")