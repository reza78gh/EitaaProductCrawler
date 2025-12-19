from utils.python_redis import pop_post, push_product
from utils.ai import post_is_product
from time import sleep


while True:
    post = pop_post()
    if post and post_is_product(post['text']):
        print('check post')
        push_product(post)
    else:
        sleep(1)


