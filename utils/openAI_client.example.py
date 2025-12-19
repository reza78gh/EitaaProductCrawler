from openai import OpenAI


def get_openAI():
    return OpenAI(
        api_key="OPENAI_API_KEY",  # با کلید واقعی خود جایگزین کنید
        base_url="https://api.avalai.ir/v1",  # آدرس پایه
    )
