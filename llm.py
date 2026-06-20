from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

MODEL = "gpt-4.1-mini"


def generate_dialogue(agent1, agent2):

    prompt = f"""
{agent1}와 {agent2}가 Maply 프로젝트에 대해 대화한다.

3~4문장 정도의 짧은 대화를 작성하라.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def extract_fact(dialogue):

    prompt = f"""
다음 대화에서 중요한 사실(Fact)을 한 줄로 추출하라.

대화:
{dialogue}

사실:
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


def generate_reflection(person1, person2, dialogue):

    prompt = f"""
{person1}가 {person2}와 대화한 후 느낀 인상을 한 문장으로 작성하라.

대화:
{dialogue}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content