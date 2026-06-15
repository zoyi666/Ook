class _Getch:
    """
    __init__: 初始化与导入
    __call__: 核心逻辑封装
    """
    def __init__(self):
        try:
            self.impl = _GetchWindows()
        except ImportError:
            self.impl = _GetchUnix()

    def __call__(self): return self.impl()


class _GetchUnix:
    def __init__(self):
        import tty, sys

    def __call__(self):
        """
        termios: 底层引擎
        tty: 便携封装
        """
        import sys, tty, termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch


class _GetchWindows:
    def __init__(self):
        import msvcrt

    def __call__(self):
        # msvcrt 是 Windows 平台专属
        import msvcrt
        # 阻塞进程，输入不会显示出来的函数
        return msvcrt.getch()

# 创建对象，方便使用
getch = _Getch()