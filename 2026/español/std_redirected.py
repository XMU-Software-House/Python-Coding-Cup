import sys

def solution(input_path, output_path):
    """
    安全复制文件，处理编码异常和IO错误
    """
    try:
        # 显式指定编码，避免跨平台默认编码差异导致的解码错误
        with open(input_path, 'r', encoding='utf-8') as fin:
            with open(output_path, 'w', encoding='utf-8') as fout:
                while True:
                    buf = fin.readline()
                    if not buf:  # 关键：检测到文件末尾（空字符串）时跳出循环
                        break
                    fout.write(buf.translate({
                        ord('Á'): 'A',
                        ord('á'): 'a',
                        ord('É'): 'E',
                        ord('é'): 'e',
                        ord('Í'): 'I',
                        ord('í'): 'i',
                        ord('Ó'): 'O',
                        ord('ó'): 'o',
                        ord('Ú'): 'U',
                        ord('ú'): 'u',
                        ord('Ü'): 'U',
                        ord('ü'): 'u',
                        ord('Ñ'): 'N',
                        ord('ñ'): 'n',
                        ord('«'): "'",
                        ord('»'): "'",
                        ord('¿'): None,
                        ord('¡'): None
                    }))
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
solution('test5.in', 'test5.out')