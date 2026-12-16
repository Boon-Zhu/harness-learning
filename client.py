from openai import OpenAI
import os

class IncompleteResponseError(Exception):
    pass

def create_client(_api_key, _base_url):
    client = OpenAI(api_key=_api_key, base_url=_base_url,timeout=60.0, max_retries=1)
    return client

def model_call_stream(_client, context, model_name, model_extra_body): 
    stream = _client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", model_name),
        messages=context,
        extra_body=model_extra_body,
        stream=True,
    )


    for chunk in stream:
        if chunk.choices:
            content = chunk.choices[0].delta.content
            if content:
                yield content

            if chunk.choices[0].finish_reason == "stop":
                exist_finish_reason =1
                return
            elif chunk.choices[0].finish_reason == "length":
                exist_finish_reason=1
                raise IncompleteResponseError

        else: continue

    raise IncompleteResponseError
    

def model_call(_client, context, model_name, model_extra_body): 
    response = _client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", model_name),
        messages=context,
        extra_body=model_extra_body
    )
    
    if not response.choices:
        return None

    return response.choices[0].message.content