import sys
import getch


# 读取文件
def execute(filename:str):
    try:
        with open(filename) as f:
            evaluate(f.read())
    except FileNotFoundError:
        print(f"File {filename} not found")

# 解析代码
def evaluate(code):
    # 简单清洗代码
    code = cleanup(list(code))
    # 分析循环，返回字典
    bracemap = buildbracemap(code)
    """
    cells: list[int]    -> 存储条带
    codeptr: int        -> 代码指针
    cellptr: int        -> 条带指针
    """
    cells, codeptr, cellptr = [0], 0, 0
    # 核心处理逻辑
    # 当代码指针未到代码末尾时进入循环
    while codeptr < len(code):
        # 取出指针当前指向的代码
        command = code[codeptr]

        # 代码为 > 时，指针向右移，即 +1
        if command == ">":
            cellptr += 1
            if cellptr == len(cells): cells.append(0)
        # 代码为 < 时，指针向左移，即 -1
        # if 判断避免索引为负数
        if command == "<":
            cellptr = 0 if cellptr <= 0 else cellptr - 1
        # 代码为 + 时，指针指向的数据 +1，if 判断避免溢出
        if command == "+":
            cells[cellptr] = cells[cellptr] + 1 if cells[cellptr] < 255 else 0
        # 代码为 - 时，指针指向的数据 -1，if 判断避免溢出
        if command == "-":
            cells[cellptr] = cells[cellptr] - 1 if cells[cellptr] > 0 else 255

        # 循环处理部分
        # 如果当前数据为0，则进入循环，让指针读取循环开始的索引值
        if command == "[" and cells[cellptr] == 0: codeptr = bracemap[codeptr]
        # 如果当前数据不为0，则继续循环，让指针继续读取循环开始的索引值
        if command == "]" and cells[cellptr] != 0: codeptr = bracemap[codeptr]

        # 将数据转换为字符输出到终端
        if command == ".": sys.stdout.write(chr(cells[cellptr]))
        # 接收输入
        if command == ",": cells[cellptr] = ord(getch.getch())

        # 执行完当前代码后代码指针+1
        codeptr += 1

# 清洗函数，逻辑特别简单
def cleanup(code:list) -> str:
    # filter是一个"过滤器"，只筛选Ture部分
    return ''.join(filter(lambda x: x in ['.', ',', '[', ']', '<', '>', '+', '-'], code))


def buildbracemap(code:str) -> dict:
    temp_bracestack, bracemap = [], {}
    # 处理循环
    for position, command in enumerate(code):
        # 当循环开始时，把当前索引存入临时列表中
        if command == "[": temp_bracestack.append(position)
        # 当循环结束时
        if command == "]":
            # 将循环索引按照就近原则进行两两配对保存到字典中
            start = temp_bracestack.pop()
            bracemap[start] = position
            bracemap[position] = start
    # 返回记录了循环配对信息的字典
    return bracemap


def main():
    # 终端交互部分
    if len(sys.argv) == 2:
        # 读取输入的第二个参数（文件名）
        execute(sys.argv[1])
    else:
        print("Please use the following command:")
        print("  - python3 brainfuck.py <filename> (Windows/Linux/macOs)")
        print("  - ./brainfuck.py <filename> (Linux/macOs)")


if __name__ == "__main__": main()