#!/usr/bin/env python3
"""Lint a single outbound brief offline, without printing its contents."""
import argparse
import re
import sys
import unicodedata
from urllib.parse import unquote

LINK_SCHEME = r"(?:https?|plugin|ssh)://"
LINK = re.compile(LINK_SCHEME + r"[^\s<>()\[\]{}\"'`\\,;，。！？；、【】《》“”‘’]*", re.IGNORECASE)

RULES = [
    ("本机或相对路径", r"(?i)(?:file\s*:|[a-z]:[\\/]|\\\\|(?:[~/.$]+|%userprofile%|%appdata%)[\\/]|\$\{?(?:HOME|TMPDIR)\}?|/(?:users|home|private|tmp|var|volumes|opt|mnt|root|etc|usr|system|library|applications|workspace|documents|downloads|data|storage|desktop|srv)(?:/|\b)|(?:^|[\s(\x60\"'])/(?!/)[^\s/]+/|(?:[\w.-]+/)+[\w.-]+\.(?:md|json|html?|txt|tsx?|png|mp4|py)\b)"),
    ("链接或会话标识", rf"(?i)(?:{LINK_SCHEME}|session(?:key|id)\s*[=:]|(?:claude|codex):[a-f\d-]{{12,}})"),
    ("文件导航", r"(?i)(?:\b(?:PROMPT|CLAUDE|README|AGENTS)\.md\b|(?:先读|读取|打开|参考|查看).{0,12}(?:文件夹|目录下|提示词文件|说明文件|\.(?:txt|md|json)))"),
    ("等待确认", r"(?:等我|等用户|请回复|等待|待我|先让我)[^，。！？；]{0,6}(?:批准|确认|同意|审核|审片)|确认后再"),
]
OPTIONAL = [
    ("预设时长或帧率", r"(?i)(?:\d+(?:\.\d+)?\s*(?:秒|分钟|分半|毫秒|帧|fps\b|s\b|min\b)|[一二三四五六七八九十百两半]+(?:秒|分钟|分半)|\d{1,2}:\d\d\s*[-~至–—])"),
    ("实现方式或制作流程", r"(?i)(?:gsap|three\.?js|manim|remotion|canvas\s*2d|webgl|ffmpeg|blender|playwright|setTime\s*\(|逐帧渲染|分镜表|先出静帧|先交分镜|逐镜确认)"),
]

def inspect(text, specs=False):
    text = unicodedata.normalize("NFKC", text)
    for _ in range(3):
        text = unquote(text)
    text = "".join(c for c in text if unicodedata.category(c) != "Cf")
    if not text.strip():
        return ["正文为空"]
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        for label, pattern in (RULES if specs else RULES + OPTIONAL):
            candidate = line
            if label == "本机或相对路径":
                candidate = LINK.sub(" ", line)
            elif label == "等待确认":
                # Negative instructions such as “不用等我确认” request direct delivery.
                candidate = re.sub(
                    r"(?:不用|无需|不必|不需要|不要|别|无须|不再|不)\s*(?:再|另行)?\s*(?:等我|等用户|等待|待我|先让我)[^，。！？；]{0,6}?(?:批准|确认|同意|审核|审片)(?:后再)?",
                    "", line)
            if re.search(pattern, candidate):
                issues.append(f"第 {i} 行请检查{label}")
    return issues

def main():
    ap = argparse.ArgumentParser(description="检查一条纯文本提示词。不联网，不写文件，不显示原文。")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--allow-specs", action="store_true", help="略过时长和制作规格提醒")
    mode.add_argument("--strict-specs", action="store_true", help="兼容旧版，规格提醒也返回非零状态")
    args = ap.parse_args()
    try:
        text = sys.stdin.buffer.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        sys.exit("请输入 UTF-8 文本。")
    errors = inspect(text, specs=not args.strict_specs)
    if not args.allow_specs and not args.strict_specs:
        notes = [n for n in inspect(text) if n not in errors]
        if notes:
            print("以下仅作提醒，作者指定的内容可以保留。")
            print("\n".join(notes))
    print("\n".join(errors) if errors else "未发现常见路径或交接问题。")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
