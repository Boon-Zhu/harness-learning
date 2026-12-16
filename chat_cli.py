import message_manager
import client
import config
import openai

import json

def main():
    try:
        context=[]
        request_context=[]

        turn=0

        try:
            api_key, base_url, model_name, model_extra_body=config.config_switch("deepseek-flash")
        except KeyError:
            print("API Key 为空")
            return

        if(api_key.strip()==""):
            print("API Key 为空")
            return

        
        try:
            _client=client.create_client(api_key, base_url)
        except KeyError:
            print("配置问题")
            return

        print("选择模式")
        stream_mode=input("选择模式,使用stream输入1, 不使用stream输入0")

        while True:        
            
            text=input("user")
            
            request_context=context.copy()

            match text:
                case "/reset":
                    context=[]
                    print("对话历史已清空")

                case "/exit":
                    break

                case _:
                    if(text.strip()==""):
                        print("输入为空")
                        continue
                    
                    message_manager.add_messages(request_context,"user", text)

                    turn=turn+1

                    print(f"\n第 {turn} 轮请求：{len(request_context)} 条消息")
                    print(json.dumps(request_context, ensure_ascii=False, indent=2))

                    if stream_mode == "1":
                        try:
                            pieces=[]
                            for piece in client.model_call_stream(_client, request_context, model_name, model_extra_body):
                                pieces.append(piece)
                                print(piece, end="", flush=True)

                            response_content="".join(pieces)

                        except client.IncompleteResponseError as error:
                            print("error")
                            continue
                        except openai.APITimeoutError:
                            print("超时")
                            continue
                        except openai.AuthenticationError:
                            print("检查API Key")
                            exit()
                        except openai.APIConnectionError:
                            print("连接失败")
                            continue
                        except openai.RateLimitError:
                            print("限流")
                            continue
                    else:
                        try:
                            response_content=client.model_call(_client, request_context, model_name, model_extra_body)
                        except openai.APITimeoutError:
                            print("超时")
                            continue
                        except openai.AuthenticationError:
                            print("检查API Key")
                            exit()
                        except openai.APIConnectionError:
                            print("连接失败")
                            continue
                        except openai.RateLimitError:
                            print("限流")
                            continue
                        
                        print(response_content)

                    if not response_content or not response_content.strip():
                        print("模型无回复")
                        continue
                        
                    
                    message_manager.add_messages(context, "user", text)
                    message_manager.add_messages(context,"assistant", response_content)

    except KeyboardInterrupt:
        return
    
                

if __name__=="__main__":
    main()


