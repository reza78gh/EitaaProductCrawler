from utils.python_redis import pop_channel, push_post
from utils.ai import channel_is_stor
from utils.eitaa_crawler import crawl_channel


# 2.channel validation
while True:
    channel = pop_channel()
    if channel:
        # validation
        is_store = channel_is_stor(channel)
        if is_store:
            print(channel, 'is store channel')

            # crawling and extract and add to queue
            print('wait for crawling...')
            crawl_channel(channel)


