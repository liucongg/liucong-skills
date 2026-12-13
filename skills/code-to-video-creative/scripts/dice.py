#!/usr/bin/env python3
"""Offline reader for prompts written in templates/inspiration.md. No web requests."""
import argparse
import json
import os
import random
import re
import sys
from pathlib import Path

CARDS = Path(__file__).resolve().parent.parent / "templates" / "inspiration.md"

def read_cards():
    result = []
    for part in CARDS.read_text(encoding="utf-8").split("\n## ")[1:]:
        lines = [s.strip() for s in part.splitlines() if s.strip()]
        number, question = lines[0].split(" ", 1)
        match = re.fullmatch(r"\[(.+?)\]\((https://[^\s)]+)\)", lines[3])
        if not (number.isdigit() and lines[1].startswith("> ") and match):
            raise ValueError("请检查灵感页的条目 " + number)
        result.append(dict(id=number, question=question, example=lines[1][2:],
                           note=lines[2], source=match[1], url=match[2]))
    return result

def history():
    name = os.environ.get('CTV_HISTORY')
    if not name or not Path(name).is_file():
        return []
    rows = []
    for line in Path(name).read_text(encoding='utf8').splitlines():
        try:
            data = json.loads(line)
        except ValueError:
            continue
        if isinstance(data, dict):
            rows.append(data)
    return rows

def main():
    ap = argparse.ArgumentParser(description="从原作和问题里找灵感。只展示，不生成委托。")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for action in ('roll','find','list'):
        a = sub.add_parser(action)
        if action == 'roll':
            a.add_argument('-n', type=int, default=3)
            a.add_argument('--seed', type=int)
        if action == 'find':
            a.add_argument('term', help="编号或关键词，如 05、剪纸、声音")
        a.add_argument('--json',action='store_true')
        a.add_argument('--full','--production',dest='full',action='store_true',help="含例句与观察笔记")
    l = sub.add_parser('log', help='在你已指定的历史文件里记下喜欢的条目')
    l.add_argument('--id')
    for name in ('title','form','art','topic','viewpoint','rhythm','sound','tech','constraint'):
        l.add_argument('--'+name,help=argparse.SUPPRESS if name!='title' else '自定标题')
    h = sub.add_parser('history')
    h.add_argument('-n',type=int,default=12)
    args = ap.parse_args()
    items = read_cards()
    if getattr(args,'n',1) < 1:
        ap.error('数量应为正整数')
    if args.cmd=='log':
        name=os.environ.get('CTV_HISTORY')
        if not name:
            ap.error('历史默认关闭。需要记录时先设置 CTV_HISTORY。')
        row={k:v for k,v in vars(args).items() if k!='cmd' and v}
        if not row: ap.error('请给条目编号或标题')
        if args.id:
            row['id']=args.id.zfill(2)
            if not any(c['id']==row['id'] for c in items):ap.error('未找到该编号')
        with Path(name).open('a',encoding='utf8') as stream:
            stream.write(json.dumps(row,ensure_ascii=False)+'\n')
        return
    if args.cmd=='history':
        for row in history()[-args.n:]:print(json.dumps(row,ensure_ascii=False))
        return
    if args.cmd=='find':
        term=args.term.strip().casefold()
        items=[c for c in items if (c['id']==term.zfill(2) if term.isdigit()
               else term in ' '.join(c.values()).casefold())]
        if not items:ap.error('没有匹配的条目，可用 list 浏览全部标题')
    if args.cmd=='roll':
        if args.n>len(items):ap.error('当前共有 '+str(len(items))+' 条')
        rng=random.Random(args.seed)
        skip={str(x.get('id','')) for x in history()[-12:]}
        rng.shuffle(items)
        items.sort(key=lambda v:v['id'] in skip)
        items=items[:args.n]
    if args.json:
        print(json.dumps(items if args.full else [{k:c[k] for k in ('id','question','url')} for c in items],ensure_ascii=False,indent=2))
        return
    for c in items:
        print(c['id'],c['question']+'？')
        if args.full:print('  '+c['example']+'\n  '+c['note'])
        if args.cmd!='list' or args.full: print('  '+c['source']+'  '+c['url']+'\n')

if __name__=='__main__':
    main()
