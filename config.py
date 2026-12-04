import os

def config_switch(config_name):
    match config_name:
        case "deepseek-flash":
            api_key=os.environ["DEEPSEEK_API_KEY"]
            base_url="https://api.deepseek.com"
            model_name="deepseek-flash"
            model_extra_body={"thinking":{"type":"disabled"}}
        case _:
            raise TypeError
    return api_key, base_url, model_name, model_extra_body

