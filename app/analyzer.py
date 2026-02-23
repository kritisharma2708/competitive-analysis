from openai import OpenAI

from app.config import settings
from app.models import CompetitiveAnalysis
from app.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

MAX_SEARCH_DATA_CHARS = 60_000

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def analyze_product(product_name: str, search_data: str) -> CompetitiveAnalysis:
    if len(search_data) > MAX_SEARCH_DATA_CHARS:
        search_data = search_data[:MAX_SEARCH_DATA_CHARS]

    user_prompt = USER_PROMPT_TEMPLATE.format(
        product_name=product_name,
        search_data=search_data,
    )

    completion = client.beta.chat.completions.parse(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        response_format=CompetitiveAnalysis,
    )

    return completion.choices[0].message.parsed
