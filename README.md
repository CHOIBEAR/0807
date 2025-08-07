# 0807
📘 FastAPI 학습 정리 요약 – 2025년 8월 7일 기준  
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 [전체 구조 설계도]

project/
├── main.py               # FastAPI 앱 실행 진입점
├── config/
│   ├── info.py           # FastAPI 설정 (title, docs_url 등)
│   └── routes.py         # 앱별 라우터 구성
├── controller/
│   └── root.py           # 앱 리스트 등록
├── service/
│   ├── app01.py          # CRUD 기능 모음 1 (GET, POST, PUT, DELETE)
│   └── app02.py          # CRUD 기능 모음 2 (Form 처리 포함)
├── static/
│   └── index.html        # 정적 HTML 폼 파일
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [1] main.py – 애플리케이션 시작점

- `FastAPI(**info.api_config)` → 설정 불러와 앱 생성
- `app.include_router(**route)` → 라우터 리스트 등록
- `app.mount()` → `/static/index.html` 같은 HTML 파일 제공

```python
from fastapi import FastAPI
from config import info, routes
from fastapi.staticfiles import StaticFiles

app = FastAPI(**info.api_config)
for route in routes.ctrs:
  app.include_router(**route)

app.mount("/", StaticFiles(directory="static", html=True), name="static")
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [2] info.py – API 기본 설정 정의

```python
api_config = {
  "title": "UV API",
  "version": "0.0.1",
  "docs_url": "/api_docs",
  "redoc_url": None
}
```

- `docs_url="/api_docs"` 로 Swagger UI 접근 가능
- `redoc_url=None` 로 ReDoc 비활성화

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [3] routes.py – 앱 라우터 자동 연결

```python
from fastapi import APIRouter
from controller.root import apps

ctrs = []
for link in apps:
  route = APIRouter()
  for item in link["urls"]:
    route.add_api_route(**item)

  ctrs.append({
    "prefix": link["prefix"],
    "tags": link["tags"],
    "router": route
  })
```

- `apps` 리스트의 각 모듈(app01, app02)의 URL들을 자동 등록
- `add_api_route()`로 등록 후 `include_router()`에서 사용

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [4] root.py – 라우터로 등록할 앱 리스트 구성

```python
from service.app01 import study01
from service.app02 import study02

apps = [study01, study02]
```

- `study01`, `study02`를 apps 리스트에 넣어 `routes.py`로 전달

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [5] app01.py – 기본 CRUD 예제

- 경로: `/s1/`
- 동작: GET, POST, PUT, DELETE

```python
def get(): return {"test": "읽기"}
def post(): return {"test": "수정"}
def put(): return {"test": "입력"}
def delete(): return {"test": "삭제"}

study01 = {
  "prefix": "/s1",
  "tags": ["CRUD 연습"],
  "urls": [
    {"methods": ["GET"], "path": "/", "endpoint": get},
    {"methods": ["POST"], "path": "/", "endpoint": post},
    {"methods": ["PUT"], "path": "/", "endpoint": put},
    {"methods": ["DELETE"], "path": "/", "endpoint": delete},
  ]
}
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [6] app02.py – Form 기반 데이터 수신

- 경로: `/s2/`
- 특징: POST 요청에서 HTML form 값 받기 (`Form()` 사용)

```python
from fastapi import Form
from typing import Annotated

def post(txt: Annotated[str, Form(...)]):
  return {"result": txt}

study02 = {
  "prefix": "/s2",
  "tags": ["CRUD 2 연습"],
  "urls": [
    {"methods": ["POST"], "path": "/", "endpoint": post},
    ...
  ]
}
```

- `Form(...)`은 HTML 폼에서 입력된 값을 받기 위한 선언
- `txt`라는 이름으로 POST 요청의 form 값을 받음

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 [7] index.html – 정적 HTML 폼 예제

- 정적 파일로 `/` 경로에서 열 수 있음
- `/s2/`에 POST 방식으로 텍스트 데이터를 전송

```html
<form action="/s2/" method="post">
    <input type="text" name="txt" placeholder="글작성"/>
    <button type="submit">요청</button> 
</form>
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 주요 키워드 요약

|     항목          |                     설명                     |
|-------------------|---------------------------------------------|
| `Form()`          | HTML form에서 값을 받기 위한 FastAPI 함수     |
| `StaticFiles`     | 정적 파일(html, css 등) 제공을 위한 설정      |
| `add_api_route()` | 라우터에 경로를 코드로 등록하는 함수           |
| `mount()`         | 특정 디렉토리를 루트 URL에 연결               |
| `Annotated[]`     | 타입 힌트 + 메타데이터 선언 방식 (Python 3.9+)|

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ 전체 흐름 요약

1. `index.html`에서 `/s2/`로 `POST` 요청 전송
2. `app02.py`의 `post()`가 요청 받음 → 결과 반환
3. 전체 API는 `/api_docs`에서 문서 확인 가능
4. 정적 파일 제공은 `app.mount()`로 처리
5. 앱별 기능은 `root.py`와 `routes.py` 통해 자동 등록됨

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
