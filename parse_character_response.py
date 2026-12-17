import json

def parse_character_response(raw):
    data=json.loads(raw)

    if not isinstance(data, dict):
        raise ValueError("JSON顶层必须是对象")

    if "intensity" not in data:
        raise ValueError("缺少 intensity")
    if "emotion" not in data:
        raise ValueError("缺少 emotion")
    if "action" not in data:
        raise ValueError("缺少 action")

    if not type(data['intensity']) in (int,  float):
        raise ValueError("intensity 类型错误")
    if not isinstance(data['emotion'], str):
        raise ValueError("emotion  类型错误")
    if not isinstance(data['action'], str):
        raise ValueError("action 类型错误")

    allowed_emotions = {"happy", "sad", "anxiety"}
    allowed_actions={"smile", "look_away", "nod"}

    if data['emotion'] not in allowed_emotions:
        raise ValueError("不支持的情绪")
    if data['action'] not in allowed_actions:
        raise ValueError("不支持的动作 ")

    if not 0<= data['intensity']  <= 1:
        raise ValueError("intensity 超出范围")

    return data
