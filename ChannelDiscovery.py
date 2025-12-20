from utils.ai import keyword_generation
from utils.eitaa_crawler import search_channels
from utils import eitaaSessionCheck

eitaaSessionCheck.check()
# 1.channel discovery
# keyword generation by AI
keywords = keyword_generation()
for keyword in keywords:
    # find channels by keyword and add to queue
    search_channels(keyword)


