from dotenv import load_dotenv
from upstash_redis import Redis

# Load environment variables from .env file
load_dotenv()

redis = Redis.from_env()

print("Setting 'foo' to 'bar'...")
redis.set("foo", "bar")

value = redis.get("foo")
print(f"Retrieved value for 'foo': {value}")
