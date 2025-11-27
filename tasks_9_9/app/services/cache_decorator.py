import json
from functools import wraps
from fastapi.encoders import jsonable_encoder
from app.services.redis_cache import redis

def cache(expire: int = 30):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):

            filtered_kwargs = {
                k: v for k, v in kwargs.items()
                if isinstance(v, (str, int, float, bool, list, dict, type(None)))
            }

            key = f"cache:{func.__name__}:{json.dumps(filtered_kwargs, sort_keys=True)}"

            cached = await redis.get(key)
            if cached:
                return json.loads(cached)

            result = await func(*args, **kwargs)

            serializable = jsonable_encoder(result)

            await redis.set(key, json.dumps(serializable), ex=expire)

            return result

        return wrapper
    return decorator
