from fastapi import FastAPI
import uvicorn
import json
from models import UserProblem

app = FastAPI(title="Сервис заявок")

@app.get('/')
async def root():
    return {"message": "Добро пожаловать в сервис заявок"}
    
@app.post("/send")
async def send_request(data: UserProblem):
    date_format = data.detected_at.strftime("%Y%m%d_%H%M%S")
    full_name = f"{data.last_name}_{data.first_name}"
    
    file = f"problem_{full_name}_{date_format}.json"

    with open(file=file, mode="w", encoding="utf-8") as f:
        json.dump(data.model_dump(mode="json"), f, ensure_ascii=False, indent=4)
    
    return {"status": "заявка сохранена", "file": file}

if __name__ == "__main__":
    uvicorn.run (
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
)