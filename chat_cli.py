import message_manager
import os
from openai import OpenAI
import json

def main():
    client = OpenAI(
            api_key=os.environ["DEEPSEEK_API_KEY"],
            base_url="https://api.deepseek.com"
        )

    context=[]
    turn=0

    while True:
        
        text=input("user")
        match text:
            case "/reset":
                context=[]
                print("对话历史已清空")

            case "/exit":
                break

            case _:
                message_manager.add_messages(context,"user", text)
                turn=turn+1
                print(f"\n第 {turn} 轮请求：{len(context)} 条消息")
                print(json.dumps(context, ensure_ascii=False, indent=2))
                
                response = client.chat.completions.create(
                        model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),
                        messages=context,
                        extra_body={"thinking":{"type":"disabled"}}
                       )
                print(response.choices[0].message.content)
                message_manager.add_messages(context,"assistant", response.choices[0].message.content)
                

if __name__=="__main__":
    main()


