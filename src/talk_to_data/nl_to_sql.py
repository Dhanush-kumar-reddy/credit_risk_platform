from openai import OpenAI

from src.talk_to_data.prompt_templates import (
    SYSTEM_PROMPT
)


def generate_sql(
    question,
    api_key
):

    client = OpenAI(
        api_key=api_key
    )

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0
    )

    sql = (
        response
        .choices[0]
        .message
        .content
        .strip()
    )

    sql = sql.replace(
        "```sql",
        ""
    )

    sql = sql.replace(
        "```",
        ""
    )

    return sql.strip()