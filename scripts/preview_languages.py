from pathlib import Path
import html,re
r=Path(__file__).resolve().parents[1];groups=[['python','go','java','kotlin','rust','swift','c','cpp','csharp'],['typescript','javascript','react','react-ts','vue','vue-index','html','css','scss'],['vite','nuxt','next','svelte','astro','angular','tailwind','dart','flutter'],['uv','poetry','ruff','pytest','python-project','python-deps','python-build','python-version','pip'],['tox','mypy','jupyter','django','fastapi','npm','pnpm','eslint','tsconfig']]
w,h=1350,1350;s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
for j,(bg,fg) in enumerate([('#20242C','#DCE3EF'),('#F6F7FA','#29384C')]):
 ybase=j*675;s.append(f'<rect y="{ybase}" width="1350" height="675" fill="{bg}"/><text x="30" y="{ybase+40}" fill="{fg}" font-family="Arial" font-size="22">FORGE 1.6 / LANGUAGES + PYTHON TOOLCHAIN / {"DARK" if j==0 else "LIGHT"}</text>')
 for row,names in enumerate(groups):
  for col,n in enumerate(names):
   x=30+col*146;y=ybase+65+row*120;asset=r/'icons'/('file-'+n+('-light' if j and n in ['astro','ruff','pnpm','nuxt'] else '')+'.svg');body=asset.read_text().split('>',1)[1].rsplit('</svg>',1)[0]
   body=re.sub(r'id="([^"]+)"',lambda m:'id="p'+str(j)+'-'+n+'-'+m[1]+'"',body);body=re.sub(r'href="#([^"]+)"',lambda m:'href="#p'+str(j)+'-'+n+'-'+m[1]+'"',body);body=re.sub(r'url\(#([^)]*)\)',lambda m:'url(#p'+str(j)+'-'+n+'-'+m[1]+')',body)
   s.append(f'<svg x="{x}" y="{y}" width="54" height="54" viewBox="0 0 24 24">{body}</svg><svg x="{x+78}" y="{y+20}" width="16" height="16" viewBox="0 0 24 24">{body}</svg><text x="{x}" y="{y+80}" fill="{fg}" font-family="Arial" font-size="12">{html.escape(n)}</text>')
s.append('</svg>');(r/'previewIcon/languages-1.6.svg').write_text(''.join(s))
