import uvicorn
from fastapi import FastAPI
from app.api.students import router as students_router
from app.api.auth import router as auth_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(students_router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )