
import redis
import json

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

def push_url(url):
    redis_client.lpush("crawl_queue", json.dumps({"url": url}))

def pop_url():
    item = redis_client.rpop("crawl_queue")
    if item:
        return json.loads(item)
    return None
