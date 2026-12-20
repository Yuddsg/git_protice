import redis
import  os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).parents[1]
load_dotenv(dotenv_path=BACKEND_DIR / '.env', override=True)


redis_client= redis.Redis(
        host=os.getenv("REDIS_HOST"),
        port=int(os.getenv("REDIS_PORT")),
        db=int(os.getenv("REDIS_DB")),
        decode_responses=True
    )

# if __name__ == "__main__":
#     redis_client = get_redis_client()
#     print(redis_client.ping())