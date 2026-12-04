import message_manager
import client
import config

import json

def main():
    context=[]
    turn=0

    api_key, base_url, model_name, model_extra_body=config.config_switch("deepseek-flash")

    _client=client.create_client(api_key, base_url)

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
                response_content=client.model_call(_client, context, model_name, model_extra_body)
                print(response_content)
                message_manager.add_messages(context,"assistant", response_content)
                

if __name__=="__main__":
    main()


