import os
from openai import OpenAI


def main():
    client = OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com"
    )
        
    
    response = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),
        messages=[
                {"role":"user", "content":"推荐一个你喜欢的零食"}
            ],
        extra_body={"thinking":{"type":"disabled"}}
    )
    print(response.choices[0].message.content)
    





if __name__ == "__main__":
    main()
