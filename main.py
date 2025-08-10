
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home():
    return "<h1>사주 상담 FastAPI 버전 (Vercel)</h1><p>이곳에 상담 로직을 추가하세요.</p>"

@app.post("/saju")
async def saju_analysis(request: Request):
    data = await request.json()
    # 여기에서 사주 분석 로직 처리 (샘플)
    return JSONResponse({"message": "사주 분석 결과", "input": data})
