"""检查 index.json:每一项字段齐全、id 不重复、仓库地址是 GitHub、两份 README 的表里都有它。

用法:python tools/check_index.py(在仓库根目录)。有问题时逐条列出并以 1 退出。
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ID = re.compile(r'^[a-z0-9][a-z0-9-]{1,39}$')
REPO = re.compile(r'^https://github\.com/[\w.-]+/[\w.-]+(/tree/[\w.-]+(/[\w./-]+)?)?$')
LANGS = ('zh', 'en')


def problems(index, readmes):
    if index.get('version') != 1:
        yield 'version 要写 1'
    plugins = index.get('plugins')
    if not isinstance(plugins, list) or not plugins:
        yield 'plugins 要是一个不为空的列表'
        return
    seen = set()
    for n, p in enumerate(plugins, 1):
        where = f'第 {n} 项({p.get("id", "?") if isinstance(p, dict) else "?"})'
        if not isinstance(p, dict):
            yield f'{where}:要是一个对象'
            continue
        pid = p.get('id')
        if not isinstance(pid, str) or not ID.match(pid):
            yield f'{where}:id 只能用小写字母、数字和 -,2 到 40 个字'
        elif pid in seen:
            yield f'{where}:id 和前面的重复了'
        seen.add(pid)
        for key in ('name', 'description'):
            value = p.get(key)
            if not isinstance(value, dict) or any(
                not isinstance(value.get(lang), str) or not value[lang].strip() for lang in LANGS
            ):
                yield f'{where}:{key} 要写 zh 和 en 两种'
        if not isinstance(p.get('author'), str) or not p['author'].strip():
            yield f'{where}:author 不能空着'
        if not isinstance(p.get('repo'), str) or not REPO.match(p['repo']):
            yield f'{where}:repo 要是 https://github.com/作者/仓库(或 …/tree/分支/路径)'
        if not isinstance(p.get('program'), bool):
            yield f'{where}:program 要写 true 或 false(带不带程序)'
        repo = p.get('repo')
        for name, text in readmes.items():
            if isinstance(repo, str) and repo not in text:
                yield f'{where}:{name} 的插件表里没有它的仓库地址'


def main():
    index = json.loads((ROOT / 'index.json').read_text(encoding='utf-8'))
    readmes = {n: (ROOT / n).read_text(encoding='utf-8') for n in ('README.md', 'README.en.md')}
    found = list(problems(index, readmes))
    for line in found:
        print(line)
    if found:
        sys.exit(1)
    print(f'ok,{len(index["plugins"])} 个插件')


if __name__ == '__main__':
    # 自检:故意写错的几种都要被认出来。
    bad = {'version': 1, 'plugins': [
        {'id': 'A', 'name': {'zh': 'x'}, 'author': '', 'repo': 'http://x', 'description': {}, 'program': 'yes'},
    ]}
    assert len(list(problems(bad, {'README.md': ''}))) == 7
    main()
