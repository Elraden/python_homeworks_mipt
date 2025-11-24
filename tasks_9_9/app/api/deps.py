from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import datetime

security = HTTPBearer()

active_access_tokens = {}

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token not in active_access_tokens:
        raise HTTPException(status_code=401, detail="Не авторизован")

    expire = active_access_tokens[token]
    if expire < datetime.utcnow():
        del active_access_tokens[token]
        raise HTTPException(status_code=401, detail="Access token истёк")

    return True
