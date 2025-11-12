from fastapi import FastAPI, HTTPException, Body
import uvicorn

app = FastAPI(title="FastApi калькулятор")

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в FastApi калькулятор"}

@app.get("/add")
async def add(a: float, b: float):
    return {"result": a + b}

@app.get("/subtract")
async def subtract(a: float, b: float):
    return {"result": a - b}

@app.get("/multiply")
async def multiply(a: float, b: float):
    return {"result": a * b}

@app.get("/divide")
async def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Деление на ноль")
    return {"result": a / b}

@app.post("/calculate")
async def calculate(payload: dict = Body(..., example={"expression": "10 + 20 - 7 * 2"})):

    try:
        expression = payload.get("expression")

        if not expression:
            raise HTTPException(status_code=400, detail="Поле 'expression' обязательно")

        allowed = set("0123456789+-*/(). ")
        if not all(ch in allowed for ch in expression):
            raise HTTPException(status_code=400, detail="Недопустимые символы")

        result = eval(expression, {"__builtins__": None}, {})

        return {"expression": expression, "result": result}

    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Ошибка: деление на ноль")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ошибка вычисления: {e}")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
)