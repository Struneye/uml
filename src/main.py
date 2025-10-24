from calculator import add, subtract, multiply, divide
from string_utils import reverse_string, count_vowels, is_palindrome, capitalize_words

def calculator_demo():
    print("=== 计算器演示 ===")
    a, b = 20, 4
    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    print(f"{a} / {b} = {divide(a, b)}")

def string_utils_demo():
    print("\n=== 字符串工具演示 ===")
    test_str = "hello git practice"
    print(f"原始: {test_str}")
    print(f"反转: {reverse_string(test_str)}")
    print(f"元音数量: {count_vowels(test_str)}")
    print(f"首字母大写: {capitalize_words(test_str)}")
    print(f"'racecar'是回文: {is_palindrome('racecar')}")

def main():
    calculator_demo()
    string_utils_demo()

if __name__ == "__main__":
    main()
