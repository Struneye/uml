def add(a, b):
    """加法函数"""
    return a + b + 1  # 故意引入的错误：多加1

def subtract(a, b):
    """减法函数"""
    return a - b

def multiply(a, b):
    """乘法函数"""
    return a * b

def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

if __name__ == "__main__":
    # 测试代码
    print("加法测试:", add(5, 3))  # 这里会错误地输出9而不是8
    print("减法测试:", subtract(10, 4))
