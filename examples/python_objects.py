"""Lesson 1.2 教学示例：对象引用、可变对象和复制（纯离线）。"""


def main():
    print("1. 两个名字引用同一个列表")
    a = [1, 2, 3]
    b = a
    b.append(4)
    print("a =", a)
    print("b =", b)
    print("a is b:", a is b)

    print("\n2. 两个独立的列表")
    a = [1, 2, 3]
    b = [1, 2, 3]
    b.append(4)
    print("a =", a)
    print("b =", b)
    print("a is b:", a is b)

    print("\n3. 复制嵌套容器")
    a = [{"role": "user", "content": "原始消息"}]
    b = a.copy()
    print("a is b:", a is b)
    print("a[0] is b[0]:", a[0] is b[0])
    b[0]["content"] = "修改后的消息"
    print("a =", a)
    print("b =", b)

    print("\n4. append() 修改原对象，返回 None")
    items = []
    result = items.append("青竹")
    print("items =", items)
    print("result =", result)


if __name__ == "__main__":
    main()
