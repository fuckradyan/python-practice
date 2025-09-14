import redis
import time
import random


class RateLimitExceed(Exception):
    pass


class RateLimiter:
    def __init__(self, key="rate_limit", window_seconds=3, limit=5,
                 host="localhost", port=6379, db=0):
        self.redis = redis.Redis(host=host, port=port, db=db, decode_responses=True)
        self.key = key
        self.window = window_seconds
        self.limit = limit

    def test(self) -> bool:
        now = time.time()
        pipe = self.redis.pipeline()
        pipe.zremrangebyscore(self.key, 0, now - self.window)
        pipe.zadd(self.key, {str(now): now})
        pipe.zcard(self.key)
        _, _, count = pipe.execute()
        return count <= self.limit


def make_api_request(rate_limiter: RateLimiter):
    if not rate_limiter.test():
        raise RateLimitExceed
    else:
        # какая-то бизнес логика
        pass


if __name__ == '__main__':
    rate_limiter = RateLimiter()

    for _ in range(50):
        time.sleep(random.randint(1, 2))

        try:
            make_api_request(rate_limiter)
        except RateLimitExceed:
            print("Rate limit exceed!")
        else:
            print("All good")
