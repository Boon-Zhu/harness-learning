"""Lesson 1.5 教学示例：将混合逻辑拆分为职责明确的函数。"""


def before():
    prices = [10, 20, 30]
    discount = 0.1
    total = sum(prices) * (1 - discount)
    return f"应付金额：{total:.2f} 元"


def calculate_total(prices, discount):
    return sum(prices) * (1 - discount)


def format_receipt(total):
    return f"应付金额：{total:.2f} 元"


def after():
    prices = [10, 20, 30]
    discount = 0.1
    total = calculate_total(prices, discount)
    return format_receipt(total)


if __name__ == "__main__":
    before_result = before()
    after_result = after()

    print("重构前：", before_result)
    print("重构后：", after_result)
    assert before_result == after_result

    print("独立计算：", calculate_total([10, 20], 0.2))
