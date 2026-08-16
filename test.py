import sys


def main():
    # 读取全部输入，并删除末尾的换行符
    data = sys.stdin.read().rstrip("\r\n")

    # 统计数字字符的数量
    count = sum(1 for char in data if char.isdigit())

    # 每个数字由1个字符变成6个字符，因此每个数字需要额外增加5个位置
    expand_len = len(data) + count * 5

    # 初始化结果列表
    res = [""] * expand_len

    # i指向原字符串最后一个字符
    i = len(data) - 1

    # j指向结果列表最后一个位置
    j = expand_len - 1

    # 从后向前处理原字符串
    while i >= 0:
        if data[i].isdigit():
            # 将数字替换为number
            res[j - 5:j + 1] = "number"
            j -= 6
        else:
            # 非数字字符直接复制
            res[j] = data[i]
            j -= 1

        i -= 1

    return "".join(res)


if __name__ == "__main__":
    result = main()
    print(result)