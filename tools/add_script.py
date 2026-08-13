#!/usr/bin/env python3
from pathlib import Path
import sys

if len(sys.argv) < 3:
    raise SystemExit('Usage: python tools/add_script.py mk_resource "MK Resource"')
slug=sys.argv[1].strip()
title=sys.argv[2].strip()
if not slug.startswith('mk_'):
    raise SystemExit('Resource name should use mk_* naming.')
repo=Path(__file__).resolve().parents[1]
template=repo/'scripts'/'_template'
dest=repo/'scripts'/slug
if dest.exists():
    raise SystemExit(f'{slug} already exists')
dest.mkdir(parents=True)
for src in template.glob('*.md'):
    text=src.read_text(encoding='utf-8').replace('RESOURCE_NAME', slug)
    if src.name=='README.md':
        text=text.replace(f'# {slug}', f'# {title}')
    (dest/src.name).write_text(text,encoding='utf-8')
summary=repo/'SUMMARY.md'
block='\n'.join([
    f'* [{slug}](scripts/{slug}/README.md)',
    f'  * [Dependencies](scripts/{slug}/dependencies.md)',
    f'  * [Installation](scripts/{slug}/installation.md)',
    f'  * [Configuration](scripts/{slug}/configuration.md)',
    f'  * [Custom](scripts/{slug}/custom.md)',
    f'  * [Exports](scripts/{slug}/exports.md)',
])+'\n'
text=summary.read_text(encoding='utf-8')
marker='\n## Legacy & Add-ons\n'
if marker in text:
    text=text.replace(marker, '\n'+block+marker)
else:
    text += '\n'+block
summary.write_text(text,encoding='utf-8')
print(f'Created docs for {slug} and updated SUMMARY.md')
