import json
import re
from openai import OpenAI

client = OpenAI(
    api_key="sk-fa077d27b558401e83f05eed0db552f3",
    base_url="https://api.deepseek.com"
)

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.S)
    return match.group() if match else text

def generate_cards(count=5):
    prompt = f"""
    生成{count}张卡牌，输出JSON格式。

    要求：
    - 必须包含字段：
      id, name, cost, attack, defense, description, effects
    - effects 是数组，每个元素包含：
      trigger, type, target, value（可选）
    - 只输出JSON，不要解释

    示例：
    {{
      "cards": [
        {{
          "id": 1,
          "name": "示例卡",
          "cost": 1,
          "attack": 2,
          "defense": 2,
          "effects": [
            {{
              "trigger": "onPlay",
              "type": "buff",
              "target": "self",
              "attack": 1,
              "defense": 1
            }}
          ],
          "description": "入场：获得+1/+1"
        }}
      ]
    }}
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    content = response.choices[0].message.content

    # 防止返回多余内容
    content = extract_json(content)

    data = json.loads(content)

    with open("card_config.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("✅ 卡牌已生成：card_config.json")


if __name__ == "__main__":
    generate_cards(3)