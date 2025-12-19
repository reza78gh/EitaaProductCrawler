from utils.openAI_client import get_openAI
from utils.eitaa_crawler import get_description, get_latest_messages
client = get_openAI()


def send_prompt(text):
    response = client.responses.create(
        model="gpt-4o-mini", input=text
    )
    return response.output_text


def keyword_generation():
    prompt = """20 عدد کلمه کلیدی در حوزه های مختلف خرید و فروش بهم بده
    که از آنها برای تگ محصولات ممکن است استفاده شده باشد و سعی کن شامل حوزه های مختلف باشد.
    و در جواب فقط کلمات را با علامت , از هم جدا کن. مثال: پوشاک,آرایشی,لوازم خانگی
    """
    response = send_prompt(prompt)
    return tuple(keyword.strip().replace(' ', '_') for keyword in response.split(','))


def channel_is_stor(channel_id):
    channel_bio = get_description(channel_id)
    if channel_bio:
        channel_posts = '\n--- پست بعدی ----\n'.join(msg['text'] for msg in get_latest_messages(channel_id))
        prompt = f"""با توجه به اطلاعاتی که برایت میفرستم میخاهم تشخیص بدهی این کانال یک کانال فرشگاهی برای فروش محصولات هست یا خیر، توجه داشته باش که کانال تبلیغ، معرفی یا آگهی نباشد و صرفا به صورت مستقیم برای فروش محصولات باشد.
        بیو کانال: ${channel_bio}
        دو پست اخیر کانال:
        ${channel_posts}
        در جواب فقط کلمه yes اگر فروشگاه بود و no را اگر نبود ارسال کن
        """
        response = send_prompt(prompt)

        if response == 'yes':
            return True
    return False


def post_is_product(post):
    prompt = f"""این متن یک پست هست، میخاهم آن را بررسی کنی و بمن بگویی که آیا این پست برای معرفی و فروش یک محصول میباشد.
    ${post}
    
    اگه مرتبط با معرفی و فروش محصول بود فقط کلمه yes و در غیر این صورت کلمه no را ارسال کن.
    """
    resource = send_prompt(prompt)
    if resource == 'yes':
        return True
    return False
