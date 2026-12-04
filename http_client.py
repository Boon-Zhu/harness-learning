import httpx
import json
import os

def main():
    body={        
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": "推荐一个你喜欢的零食"}],
        "thinking": {"type": "disabled"}
    }

    api_key=os.environ["DEEPSEEK_API_KEY"]

    head={
        "Host": "api.deepseek.com",
        "Content-Type": "application/json",
        "Authorization": "Bearer " + api_key
    }
    

    response=httpx.post("https://api.deepseek.com/chat/completions", headers=head, json=body)

    print("HTTP Status:",response.status_code)
    if(response.status_code == 200):
        data=json.loads(response.text)
        print(data["choices"][0]["message"]["content"])
    else:
        print("Error")
    
    

if __name__=="__main__":
    main()