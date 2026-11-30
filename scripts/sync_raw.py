#!/usr/bin/env python3
"""Snapshot docs/ of smm-bible into a new raw/ unit and record the source commit.

Each run creates raw/YYYY-MM-DD-smm-bible-<sha7>/ with README.md (provenance)
and docs/ (unchanged copy without .vitepress). Existing units are never
overwritten: if the commit is already in raw/, the script reports it and exits.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'raw'
EXCLUDE = {'.vitepress'}

README = '''---
type: Source
title: "SMM Bible — снимок docs/ на commit {short}"
description: "Руководство SMM Bible (Хекслет), каталог docs/ на commit {short}."
sources:
  - resource: "https://github.com/{repo}/tree/{sha}/docs"
retrieved: "{retrieved}"
x-commit: "{sha}"
---
# SMM Bible — снимок docs/ на commit {short}

Контекст: руководство SMM Bible, авторы — Хекслет (https://smm.hexlet.io/,
https://github.com/{repo}). Снимок каталога `docs/` ветки `{ref}` на commit
`{sha}`. Материалы распространяются с сохранением атрибуции авторства.

## Материал

Каталог [docs/](docs/) — копия исходных файлов без изменений, {files} файлов.

## Ограничения

- Не скопированы служебные каталоги сайта: {excluded}.
- Ссылки вида `/guide/...` в тексте рассчитаны на сайт VitePress и
  относятся к каталогу `docs/`, а не к корню репозитория.
- Дата `retrieved` фиксирует получение, не актуальность сведений.
'''


def git(*args, cwd=None):
    return subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='mesilov/smm-bible', help='GitHub repository owner/name')
    parser.add_argument('--ref', default='main', help='branch or tag to snapshot')
    parser.add_argument('--date', default=date.today().isoformat(), help='retrieval date YYYY-MM-DD')
    args = parser.parse_args()
    date.fromisoformat(args.date)

    with tempfile.TemporaryDirectory() as tmp:
        checkout = Path(tmp) / 'src'
        git('clone', '--quiet', '--depth', '1', '--branch', args.ref,
            f'https://github.com/{args.repo}.git', str(checkout))
        sha = git('rev-parse', 'HEAD', cwd=checkout)
        short = sha[:7]

        existing = sorted(RAW.glob(f'*-smm-bible-{short}'))
        if existing:
            print(f'Commit {short} уже сохранён: {existing[0].relative_to(ROOT)}')
            return 0

        unit = RAW / f'{args.date}-smm-bible-{short}'
        docs = checkout / 'docs'
        shutil.copytree(docs, unit / 'docs', ignore=lambda d, names: EXCLUDE & set(names) if Path(d) == docs else ())
        files = sum(1 for p in (unit / 'docs').rglob('*') if p.is_file())
        (unit / 'README.md').write_text(README.format(
            repo=args.repo, ref=args.ref, sha=sha, short=short, retrieved=args.date,
            files=files, excluded=', '.join(f'`{name}`' for name in sorted(EXCLUDE))), encoding='utf-8')
    print(f'Создан {unit.relative_to(ROOT)}: commit {sha}, файлов {files}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
