from openai import OpenAI

client = OpenAI(
    api_key="sk-fa077d27b558401e83f05eed0db552f3",
    base_url="https://api.deepseek.com"
)

response = client.chat.completions.create(

    
    model="deepseek-chat",
    messages=[
        {"role": "user", "content": "只回复一句：连接成功"}
    ]
)

print(response.choices[0].message.content)