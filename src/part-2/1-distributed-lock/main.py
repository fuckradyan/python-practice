import functools
import datetime
import time
import uuid
import redis

redis_client = redis.Redis(host="localhost", port=6379, db=0)

def single(max_processing_time: datetime.timedelta):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            lock_key = f"single_lock:{func.__name__}"
            lock_value = str(uuid.uuid4()) 
            lock_timeout = int(max_processing_time.total_seconds())
            got_lock = redis_client.set(lock_key, lock_value, nx=True, ex=lock_timeout)
            if not got_lock:
                raise RuntimeError(f"Function '{func.__name__}' is already running somewhere else.")
            try:
                return func(*args, **kwargs)
            finally:
                current_value = redis_client.get(lock_key)
                if current_value and current_value.decode() == lock_value:
                    redis_client.delete(lock_key)

        return wrapper

    return decorator

@single(max_processing_time=datetime.timedelta(minutes=2))
def process_transaction():
    print("Start processing...")
    time.sleep(5)
    print("Done.")


if __name__ == "__main__":
    process_transaction()
