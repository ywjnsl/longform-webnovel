#!/usr/bin/env python3
"""Check or update the installed writing skill from a local Git checkout."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKAGE = Path("skill/longform-webnovel")


def tracked_files() -> list[Path]:
    output = subprocess.check_output(
        ["git", "ls-files", "-z", "--", PACKAGE.as_posix()], cwd=ROOT
    )
    paths = [Path(os.fsdecode(name)).relative_to(PACKAGE) for name in output.split(b"\0") if name]
    for name in ("SKILL.md", "references/writing/shared-experience.md"):
        if Path(name) not in paths:
            raise SystemExit(f"仓库缺少 {name}，请核对分支及版本。")
    return paths


def sync(home: Path, apply: bool) -> int:
    source = ROOT / PACKAGE
    target = home / "skills" / PACKAGE.name
    paths = tracked_files()
    changed = []
    for path in paths:
        src, dst = source / path, target / path
        if not src.is_file() or src.resolve() != src:
            raise SystemExit(f"请先核对仓库文件 {src}")
        if dst.resolve() != dst or (dst.exists() and not dst.is_file()):
            raise SystemExit(f"安装路径存在链接或文件冲突，请先核对 {dst}")
        if not dst.exists() or src.read_bytes() != dst.read_bytes():
            changed.append(path)
    if changed and not apply:
        print(f"有 {len(changed)} 个文件待同步。只读检查未改动文件。")
        print("\n".join(path.as_posix() for path in changed))
        return 1
    existing = [path for path in changed if (target / path).is_file()]
    if existing:
        backups = home / "backups"
        backups.mkdir(parents=True, exist_ok=True)
        # On Windows, Python's private temporary directories can exclude the
        # workspace identity. Inherit the ACL of the selected backup directory.
        backup = backups / f"longform-webnovel-{uuid.uuid4().hex}"
        backup.mkdir(mode=0o777 if os.name == "nt" else 0o700)
        for path in existing:
            (backup / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target / path, backup / path)
        print(f"已备份将被更新的文件至 {backup}")
    for path in changed:
        dst = target / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        # Stage beside the destination, on the same volume as the atomic replace.
        temporary = tempfile.NamedTemporaryFile(dir=dst.parent, delete=False)
        staged = Path(temporary.name)
        try:
            with temporary, (source / path).open("rb") as stream:
                shutil.copyfileobj(stream, temporary)
            shutil.copystat(source / path, staged)
            staged.replace(dst)
        finally:
            staged.unlink(missing_ok=True)
    for path in paths:
        if (source / path).read_bytes() != (target / path).read_bytes():
            raise SystemExit(f"同步后校验失败 {path}")
    print(f"{target} 与当前仓库的 {len(paths)} 个写作工具文件一致，含共享创作经验。")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Read-only comparison")
    mode.add_argument("--apply", action="store_true", help="Back up changed files, install and verify")
    parser.add_argument("--codex-home", type=Path, default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"))
    args = parser.parse_args()
    raise SystemExit(sync(args.codex_home.expanduser().resolve(), args.apply))
