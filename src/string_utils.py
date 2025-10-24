def reverse_string(s):
    """反转字符串"""
    return s[::-1]

def count_vowels(s):
    """统计元音字母数量"""
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char in vowels)

def is_palindrome(s):
    """检查是否为回文字符串"""
    s = s.lower().replace(' ', '')
    return s == s[::-1]

def capitalize_words(s):
    """单词首字母大写"""
    return ' '.join(word.capitalize() for word in s.split())

if __name__ == "__main__":
    # 测试代码
    test_str = "hello world"
    print(f"原始字符串: {test_str}")
    print(f"反转: {reverse_string(test_str)}")
    print(f"元音数量: {count_vowels(test_str)}")
    print(f"回文检查: {is_palindrome('racecar')}")
    print(f"首字母大写: {capitalize_words(test_str)}")
