import message_manager
import client
import config
import openai
import parse_character_response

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
        stream_mode=input("选择模式,使用stream输入1,使用角色情绪分析输入2, 不使用stream输入0")

        system_prompt = """
        你是一个游戏角色的情绪分析器。
        根据用户提供的台词，判断角色的情绪、强度和动作。

        请严格按照 JSON 格式输出。

        emotion 允许值：happy、sad、anxiety
        intensity 取值范围：0 到 1
        action 允许值：look_away、nod、smile

        输出示例：
        {
            "emotion": "anxiety",
            "intensity": 0.6,
            "action": "look_away"
        }
        """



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

                    match stream_mode:
                        case "1":
                            try:
                                pieces=[]
                                for piece in client.model_call_stream(_client, request_context, model_name, model_extra_body):
                                    pieces.append(piece)
                                    print(piece, end="", flush=True)

                                response_content="".join(pieces)

                            except client.IncompleteResponseError as error:
                                print(error)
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
                        case "2":
                            try:
                                message=[{"role": "system", "content": system_prompt}]+request_context
                                response_content_json=client.model_call_json(_client, message, model_name, model_extra_body)
                                data=parse_character_response.parse_character_response(response_content_json)
                                emotion=data['emotion']
                                intensity=data['intensity']
                                action=data['action']

                            except client.IncompleteResponseError as error:
                                print(error)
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
                            except json.JSONDecodeError:
                                print("JSON解析失败")
                                continue
                            except  ValueError as error:
                                print(error)
                                continue


                            print("角色分析结果","\n情绪:",emotion,"\n强度:",intensity, "\n动作:", action)
                            continue

                        case "0":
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


