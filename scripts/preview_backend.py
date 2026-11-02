#!/usr/bin/env python3
"""Renderable SVG preview of original Focus palette, not an IDE screenshot."""
from pathlib import Path
import html,io,tokenize,keyword,re
from generate_focus_theme import P
ROOT=Path(__file__).resolve().parents[1]
w,h=1320,1000
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{P["bg"]}"/>']
def rect(x,y,w,h,fill):parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
def text(x,y,s,c='fg',size=14,font='Arial',weight=400):parts.append(f'<text x="{x}" y="{y}" fill="{P.get(c,c)}" font-family="{font}" font-size="{size}" font-weight="{weight}">{html.escape(s)}</text>')
def icon(n,x,y,size=18):
    body=(ROOT/'icons'/(n+'.svg')).read_text().split('>',1)[1].rsplit('</svg>',1)[0]
    parts.append(f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 24 24">{body}</svg>')
rect(0,0,1320,62,P['panel']);text(28,38,'FORGE ONE DARK REFINED', '#D8DFE9',20,weight=600);text(770,37,'PYTHON BACKEND / COLOR + ICON DESIGN PREVIEW','muted',13)
rect(0,62,288,846,P['panel']);text(26,99,'BACKEND','muted',12)
entries=[('folder-py-env','.venv',0),('folder-py-cache','__pycache__',0),('folder-api','api',0),('file-python-router','user_router.py',1),('folder-services','services',0),('file-python-service','user_service.py',1),('folder-py-repositories','repositories',0),('file-python-repository','user_repository.py',1),('folder-types','schemas',0),('file-python-schema','user_schema.py',1),('folder-py-tasks','tasks',0),('file-python-task','email_task.py',1),('folder-py-migrations','alembic',0),('file-python-config','settings.py',0),('file-python-test','test_user_service.py',0),('file-env','.env',0),('file-env','.env.production',0),('file-yaml','config.yaml',0),('file-python-project','pyproject.toml',0),('file-uv','uv.lock',0)]
for i,(n,label,depth) in enumerate(entries):
    y=120+i*36
    if label=='user_service.py':rect(0,y-5,288,32,'#323B49')
    icon(n,22+depth*18,y,18);text(50+depth*18,y+14,label,'fg',13)
rect(288,62,1032,43,P['panel']);icon('file-python-service',308,75,17);text(335,89,'user_service.py','fg',13);rect(304,104,185,2,P['blue'])
code='''from enum import StrEnum
from fastapi import Depends, HTTPException

from app.repositories import UserRepository
from app.schemas import UserSchema

# Keep business rules separate from HTTP handlers.
class UserStatus(StrEnum):
    ACTIVE = "active"
    DISABLED = "disabled"


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def get_user(self, user_id: int) -> UserSchema:
        user = await self.repository.get_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=404,
                                detail="User not found")
        return UserSchema.model_validate(user)


@router.get("/users/{user_id}", response_model=UserSchema)
async def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
) -> UserSchema:
    return await service.get_user(user_id)
'''
lines=code.splitlines();size=16;cw=9.6;lh=23
rows={}
for t in tokenize.generate_tokens(io.StringIO(code).readline):
    if t.type in [tokenize.ENDMARKER,tokenize.NEWLINE,tokenize.NL,tokenize.INDENT,tokenize.DEDENT]:continue
    value=t.string;color='fg'
    if t.type==tokenize.COMMENT:color='muted'
    elif t.type==tokenize.STRING:color='green'
    elif t.type==tokenize.NUMBER:color='orange'
    elif t.type==tokenize.OP:color='punct'
    elif keyword.iskeyword(value):color='purple'
    elif value in ['UserRepository','UserService','UserSchema','UserStatus','StrEnum','HTTPException','int']:color='gold'
    elif value in ['get_user','get_by_id','model_validate','get_user_service','__init__','Depends']:color='blue'
    elif value in ['ACTIVE','DISABLED']:color='cyan'
    elif value=='self':color='muted'
    elif value=='repository' and lines[t.start[0]-1][:t.start[1]].endswith('self.'):color='red'
    elif value in ['user_id','repository','service'] and ('def ' in lines[t.start[0]-1] or t.start[0] in [27,28]):color='orange'
    elif value in ['status_code','detail','response_model']:color='orange'
    rows.setdefault(t.start[0],[]).append((t.start[1],t.end[1],value,color))
for row,line in enumerate(lines,1):
    y=143+(row-1)*lh;text(315,y,str(row),'muted',12,'monospace')
    spans=[];cursor=0
    for start,end,value,color in rows.get(row,[]):
        spans.append(html.escape(line[cursor:start]))
        spans.append(f'<tspan fill="{P[color]}">{html.escape(value)}</tspan>')
        cursor=end
    spans.append(html.escape(line[cursor:]))
    parts.append(f'<text x="355" y="{y}" xml:space="preserve" fill="{P["fg"]}" font-family="monospace" font-size="{size}">{"".join(spans)}</text>')
rect(0,908,1320,92,P['panel']);text(28,943,'One Dark Pro palette / brighter comments / explicit Python semantic roles','fg',16);text(28,974,'24 px icon canvases · uniform proportions · transparent file symbols · layered folder silhouettes','muted',13)
parts.append('</svg>');(ROOT/'previewIcon/backend-refined-1.7.1.svg').write_text(''.join(parts))
