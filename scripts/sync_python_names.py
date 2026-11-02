#!/usr/bin/env python3
"""Index Python basenames only, for native icon-theme exact-name matching.

Usage: python3 scripts/sync_python_names.py /path/to/backend [more paths]
Then run scripts/build.py and scripts/package.py and reinstall the VSIX.
No source text, credentials, imports or runtime code are read or executed.
"""
from pathlib import Path
import argparse,json,os
from python_backend import classify,ROOT
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('projects',nargs='+',type=Path)
args=parser.parse_args()
output=ROOT/'assets/python-local-names.json'
names=json.loads(output.read_text()) if output.exists() else {}
skip={'.git','.venv','venv','env','__pycache__','node_modules','site-packages','.mypy_cache','.pytest_cache','.ruff_cache','.tox','.nox'}
for project in args.projects:
    if not project.is_dir():parser.error(f'Not a directory: {project}')
    for parent,folders,files in os.walk(project,followlinks=False):
        folders[:]=[f for f in folders if f not in skip and not f.startswith('.')]
        for name in files:
            if name.lower().endswith(('.py','.pyi')):
                role=classify(name)
                if role:names[name.lower()]=role
output.write_text(json.dumps(dict(sorted(names.items())),indent=2)+'\n')
print(f'Indexed {len(names)} distinct Python filenames; source contents were not read.')
