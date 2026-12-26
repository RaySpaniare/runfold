# -*- coding: utf-8 -*-
"""
@File    : main.py
@Time    : 2026-12-26
@Desc    : 解码由小写 ASCII 字母和无前导零的正整数构成的一行游程。
           每次处理一个 .in 文件，按原顺序展开各段，写入同名 .out
           文件并附加一个 LF。单个游程直接展开；较长输入在 C 实现的
           bytes 操作中分离字母和计数，再用小型字典复用常见展开结果。
           计数大于字典上限时直接按整数重复，不限制合法的大计数。
@Notice  : Python 3.13 标准库。输入按评测契约有效。
"""

from os import environ, listdir
from os.path import join


LETTERS = b"abcdefghijklmnopqrstuvwxyz"
DIGITS_AND_LF = b"0123456789\n"
SEPARATORS = bytes.maketrans(LETTERS, b" " * len(LETTERS))


def decode(encoded):
    """返回解码字节和单个 LF。"""
    symbols = encoded.translate(None, DIGITS_AND_LF)
    if len(symbols) == 1:
        return symbols * int(encoded[1:]) + b"\n"

    # 单位数计数时固定步长提取，省去拆分以及逐项整数转换。
    one_byte = tuple(bytes((c,)) for c in LETTERS)
    if len(symbols) < 32:
        # 短行直接展开，省去构建查找表的开销。
        counts = encoded.translate(SEPARATORS).split()
        pieces = [one_byte[c - 97] * int(n) for c, n in zip(symbols, counts)]
    elif len(encoded) == len(symbols) * 2 + 1:
        small = tuple(tuple(letter * n for n in range(10)) for letter in one_byte)
        pieces = [small[c - 97][n - 48] for c, n in zip(symbols, encoded[1::2])]
    else:
        counts = encoded.translate(SEPARATORS).split()
        common = tuple(str(n).encode("ascii") for n in range(1, 24))
        short = tuple(
            {token: letter * n for n, token in enumerate(common, 1)}
            for letter in one_byte
        )
        pieces = [
            short[c - 97].get(n) or one_byte[c - 97] * int(n)
            for c, n in zip(symbols, counts)
        ]
    pieces.append(b"\n")
    return b"".join(pieces)


def main():
    input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(name for name in listdir(input_dir) if name.endswith(".in"))
    with open(join(input_dir, name), "rb") as source:
        encoded = source.read()
    with open(join(output_dir, name[:-3] + ".out"), "wb") as target:
        target.write(decode(encoded))


if __name__ == "__main__":
    main()
