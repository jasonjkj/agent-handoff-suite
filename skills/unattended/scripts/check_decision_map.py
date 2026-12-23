#!/usr/bin/env python3
"""decision-map 完整性校验：编号 1..N 是否每个都有表格行。

用法：
    python3 <path>/check_decision_map.py [map_path] [--count N]

退出码：
    0 = 编号全齐（打印「缺: 无」）
    1 = 有缺号（打印「缺: [列表]」）
    2 = map 文件读不到
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# 默认解析到脚本自身所在的 references/decision-map.md，保证从任意工作目录都能运行。
DEFAULT_MAP = str(Path(__file__).resolve().parent.parent / "references" / "decision-map.md")
DEFAULT_COUNT = 28


def missing_numbers(text: str, count: int) -> list[int]:
    """返回 1..count 中没有以「| <编号> |」表格行出现的编号。"""
    missing: list[int] = []
    for n in range(1, count + 1):
        # 锚定行首 + 竖线边界，避免查 7 时误匹配 17 / 27
        if not re.search(rf"^\|\s*{n}\s*\|", text, re.MULTILINE):
            missing.append(n)
    return missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验 decision-map 编号 1..N 是否齐全")
    parser.add_argument("map_path", nargs="?", default=DEFAULT_MAP, help="decision-map 路径（相对运行目录）")
    parser.add_argument("--count", type=int, default=DEFAULT_COUNT, help="应存在的编号总数，默认 28")
    args = parser.parse_args(argv)

    path = Path(args.map_path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"读不到 map: {path}（{exc}）", file=sys.stderr)
        return 2

    missing = missing_numbers(text, args.count)
    if missing:
        print(f"缺: {missing}")
        return 1
    print("缺: 无")
    return 0


if __name__ == "__main__":
    sys.exit(main())
