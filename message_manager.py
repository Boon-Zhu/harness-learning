def create_history():
    items = []
    return items

def add_messages(history_message, role, content):
    history_message.append({"role": role, "content": content})
   

def display_history(history_messages):
    for message in history_messages:
        print(message["role"], ": ", message["content"])
                    

def main():
    A = create_history()
    B = create_history()

    add_messages(A, "user", "今天晚上吃什么呢")
    add_messages(A, "assistant", "晚上当然是吃晚饭")

    add_messages(B, "user", "Doritos最好吃的口味是香辣味")

    display_history(A)
    display_history(B)


if __name__ == "__main__":
    main()