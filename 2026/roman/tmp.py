import sys

def safe_copy(input_path):
    """
    安全复制文件，处理编码异常和IO错误
    """
    x = 0
    try:
        # 显式指定编码，避免跨平台默认编码差异导致的解码错误
        with open(input_path, 'r', encoding='utf-8') as fin:
            S = set()
            while True:
                x += 1
                buf = fin.readline()
                if not buf:  # 关键：检测到文件末尾（空字符串）时跳出循环
                    break
                for c in buf:
                    if ord(c) > 127 or c == '\r':
                        S.add(c)
            print(S)
            
    except FileNotFoundError:
        print(f"错误：文件 '{input_path}' 不存在。", file=sys.stderr)
    except UnicodeDecodeError as e:
        print(f"错误：编码解码失败。请检查文件编码是否为 UTF-8。详情: {e}", file=sys.stderr)
    except IOError as e:
        print(f"错误：IO 操作失败。详情: {e}", file=sys.stderr)
    except Exception as e:
        print(f"发生未知错误: {e}", file=sys.stderr)
        raise  # 重新抛出异常，方便调试

# 执行复制
safe_copy('test2.in')