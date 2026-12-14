from pathlib import Path
import html,re
root=Path(__file__).resolve().parents[1]; icons=root/'icons'
items=[('file-typescript','TypeScript'),('file-javascript','JavaScript'),('folder-app','app'),('folder-source','src'),('file-docker','compose.yaml'),('file-python','Python'),('file-python-model','model.py'),('file-python-schema','schema.py'),('file-python-service','user_service.py'),('file-python-router','user_router.py'),('file-python-repository','user_repos.py'),('folder-services','services'),('folder-router','router'),('folder-py-repositories','repos'),('file-ai-agent','AGENTS.md'),('file-ai-skill','SKILL.md'),('file-ai-prompt','prompt.md'),('file-ai-mcp','mcp.json'),('file-ai-agent-flow','langgraph.json'),('folder-ai-agent','.agents'),('folder-ai-skill','skills'),('folder-ai-prompt','prompts'),('folder-ai-mcp','mcp'),('folder-ai-agent-flow','agent_workflows')]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="650">'];serial=0
for k,(bg,fg) in enumerate([('#282c34','#CDD3DE'),('#F5F7FA','#303B4C')]):
 base=k*325;s.append(f'<rect y="{base}" width="1220" height="325" fill="{bg}"/><text x="24" y="{base+30}" fill="{fg}" font-family="Arial" font-size="17">FORGE 1.8 / {"DARK" if k==0 else "LIGHT"} / 48 PX + 16 PX</text>')
 for i,(name,label) in enumerate(items):
  x=24+(i%8)*150;y=base+47+(i//8)*91
  for dx,dy,size in [(0,0,48),(74,16,16)]:
   serial+=1;prefix=f'a{serial}-';body=(icons/(name+'.svg')).read_text().split('>',1)[1].rsplit('</svg>',1)[0]
   body=re.sub(r'(id="|href="#|url\(#)([^"\)]+)',lambda m:m[1]+prefix+m[2],body)
   s.append(f'<svg x="{x+dx}" y="{y+dy}" width="{size}" height="{size}" viewBox="0 0 24 24">{body}</svg>')
  s.append(f'<text x="{x}" y="{y+67}" fill="{fg}" font-family="Arial" font-size="12">{html.escape(label)}</text>')
s.append('</svg>');(root/'previewIcon/agent-backend-1.8.svg').write_text(''.join(s))
