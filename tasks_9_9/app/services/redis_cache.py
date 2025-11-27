from redis.asyncio import Redis
from app.config.settings import settings

redis = Redis(
    host=settings.redis_host,
    port=settings.redis_port,
    db=settings.redis_db,
    encoding="utf-8",
    decode_responses=True
)

class RedisCache:
    async def get(self, key: str):
        return await redis.get(key)

    async def set(self, key: str, value: str, expire: int = 60):
        return await redis.set(key, value, ex=expire)

redis_cache = RedisCache()
