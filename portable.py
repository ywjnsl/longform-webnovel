"""Package the writing workflow and private short stories for offline handoff."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
SKILL = Path('skill/longform-webnovel')
MANIFEST = '工具校验.json'
GUIDE = '''# 私人创作工作区

请在这里直接使用随包的 `skill/longform-webnovel/SKILL.md` 和同目录资料、脚本。
首次接手或换机时先运行 `python3 -X utf8 portable.py --check`，Windows 可用 `py -3 -X utf8` 启动。
若校验有差异，说明差异，不宣称版本一致。不要自动覆盖本机已安装的副本。
先读 `skill/longform-webnovel/references/writing/shared-experience.md`。如有 `创作稿/创作经验.md` 再读私人偏好。已有作品再读其目录里的 `复盘.md` 和本次需要的正文、统计窗口。
后台数据复盘按 `skill/longform-webnovel/references/publishing/performance-feedback.md` 执行。
新短故事放入 `创作稿/书名/书名.txt`。换机时用 `python3 -X utf8 portable.py --pack` 重新生成私用包。
包里有未公开稿件和私人数据，请勿上传公共仓库。两台电脑各自改过的稿件先比对再合并。
'''


def tools(root: Path) -> dict:
    paths = [root / 'portable.py', root / 'LICENSE']
    paths.extend(p for p in (root / SKILL).rglob('*') if p.is_file()
                 and p.suffix in {'.py', '.md', '.json', '.yaml'} and '__pycache__' not in p.parts)
    for name in ('SKILL.md', 'scripts/performance_feedback.py', 'references/writing/short-story-craft.md',
                 'references/writing/shared-experience.md'):
        if root / SKILL / name not in paths:
            raise SystemExit(f'缺少工具文件 {name}')
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(paths)}


def private_files(root: Path) -> dict:
    library = root / '创作稿'
    patterns = ['创作经验.md', '*/*.txt', '*/复盘.md', '*/performance/*-复盘/*.json']
    selected = {}
    for pattern in patterns:
        for path in sorted(library.glob(pattern)):
            if not path.is_file() or any(part.startswith('.') for part in path.relative_to(root).parts):
                continue
            if path.resolve() != path:
                raise SystemExit(f'请先核实链接所指的私有文件 {path}')
            selected[path.relative_to(root).as_posix()] = path.read_bytes()
    return selected


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--pack', action='store_true', help='Include local manuscripts and feedback in a private ZIP')
    args = parser.parse_args()
    files = tools(ROOT)
    current = {name: hashlib.sha256(content).hexdigest() for name, content in files.items()}
    manifest = ROOT / MANIFEST
    if manifest.is_file():
        expected = json.loads(manifest.read_text(encoding='utf-8'))
        changes = sorted(k for k in current.keys() | expected.keys() if current.get(k) != expected.get(k))
        if changes:
            raise SystemExit('随包工具发生变化，请核对版本\n' + '\n'.join(changes))
    elif args.check:
        raise SystemExit('未找到随包校验清单。请在解压后的换机包中运行检查。')
    if args.check:
        print(f'已核对 {len(files)} 个工具文件，均与打包时一致。创作稿可独立编辑。')
        return
    private = private_files(ROOT)
    if not private:
        raise SystemExit('创作稿目录没有可携带的稿件或经验记录。')
    files.update(private)
    files[MANIFEST] = json.dumps(current, ensure_ascii=False, indent=2).encode('utf-8')
    files['AGENTS.md'] = GUIDE.encode('utf-8')
    output = ROOT / datetime.now().strftime('创作换机包-%Y%m%d-%H%M%S.zip')
    with ZipFile(output, 'x', compression=ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr('私人创作工作区/' + name, content)
    print(f'已生成 {output}，含以下私人资料，请勿公开。')
    print('\n'.join(private))


if __name__ == '__main__':
    main()
