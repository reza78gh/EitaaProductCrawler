from utils.redis_client import get_redis
import json

r = get_redis()


def push_queue(queue_name: str, data):
    r.lpush(queue_name, json.dumps(data, ensure_ascii=False))


def pop_queue(queue_name: str):
    data = r.rpop(queue_name)
    return json.loads(data) if data else None


def push_channel(channel):
    push_queue("channels", channel)


def pop_channel():
    return pop_queue("channels")


def push_post(post):
    push_queue("posts", post)


def pop_post():
    return pop_queue("posts")


def push_product(product):
    push_queue("products", product)


def pop_product():
    return pop_queue("products")
