"""Transparent language marks and distinct Python tooling silhouettes.

Every mark is uniformly fitted into the same 20px safe area. A square
canvas is an export format, not a requirement to draw a square background.
"""
from pathlib import Path
import json
from language_logos import artwork
ROOT = Path(__file__).resolve().parents[1]
BOUNDS = json.loads((ROOT/'scripts/logo-bounds.json').read_text())
SOURCES = {n:n for n in ['docker','go','java','kotlin','swift','c','typescript','javascript','react','vue','dart','flutter','vite','svelte','html','css','scss','npm','pnpm','yarn','webpack','eslint','astro','angular','uv','ruff','poetry','pytest']}
SOURCES.update({'rust':'ferris','cpp':'cplusplus','csharp':'csharp','nuxt':'nuxtjs','next':'nextjs','tailwind':'tailwindcss','react-ts':'react','vue-index':'vue','declaration':'typescript','tsconfig':'typescript'})
CUSTOM = {
 'yaml': '<rect x="0" y="2" width="6" height="5" rx="1" fill="#CB9CB3"/><rect x="10" y="3" width="14" height="3" rx="1" fill="#A4ACB9"/><rect x="4" y="10" width="6" height="5" rx="1" fill="#CB9CB3"/><rect x="14" y="11" width="10" height="3" rx="1" fill="#A4ACB9"/><rect x="4" y="18" width="6" height="5" rx="1" fill="#CB9CB3"/><rect x="14" y="19" width="10" height="3" rx="1" fill="#A4ACB9"/>',
 'env': '<path fill="#75C6A3" fill-rule="evenodd" d="M9 0a9 9 0 1 0 6.8 14.9L20 19v3h4v-6l-6.1-6.1A9 9 0 0 0 9 0Zm-2 5a3 3 0 1 1 0 6 3 3 0 0 1 0-6Z"/>',

 'java': '<path fill="#ED252A" d="M14 0c3 4-5 5-3 9C4 5 15 4 14 0Zm4 3c3 4-6 5-4 9-6-4 4-6 4-9Z"/><path fill="#1F9DD2" d="M3 12h14v3h2a2 2 0 0 0 0-4h-1V9h1a4 4 0 0 1 0 8h-2a7 7 0 0 1-14-3Zm-2 9h22v2H1Z"/>',
 'pdm': '<path fill="#73BF43" d="M12 0 23 6v12l-11 6L1 18V6Z"/><path fill="white" d="M8 6h6a5 5 0 0 1 0 10h-2v4H8Zm4 4v3h2a1.5 1.5 0 0 0 0-3Z"/>',
 'hatch': '<path fill="#49A88D" d="M7 0h10l7 16-6 8H6l-6-8Z"/><path fill="#E9F5DD" d="M6 6h4v5h4V6h4v13h-4v-5h-4v5H6Z"/>',
 'cookiecutter': '<path fill="#D7A36C" d="M12 0h4a6 6 0 0 0 8 8v4A12 12 0 1 1 12 0Z"/><circle fill="#704322" cx="8" cy="7" r="2"/><circle fill="#704322" cx="6" cy="15" r="2"/><circle fill="#704322" cx="15" cy="17" r="2"/>',
 'conda': '<path fill="#44A833" d="M12 0a12 12 0 1 0 12 12h-5a7 7 0 1 1-7-7Zm4 0v5h8V0Z"/>',
 'vitest': '<path fill="#FCC72B" d="m13 0-9 13h7l-2 9L22 7h-8Z"/><path fill="#72BC49" d="m0 15 4-4 6 7 10-9 4 4-14 11Z"/>',

 'python-project': '<path fill="#3776AB" d="M12 0 23 6v12l-11 6L1 18V6Zm0 4L5 8v8l7 4 7-4V8Z"/><path fill="#FFD343" d="M10 7h4v3h3v4h-3v3h-4v-3H7v-4h3Z"/>',
 'python-deps': '<path fill="#3776AB" d="M1 4 7 1l6 3-6 3Zm0 3 5 2v7l-5-3Zm7 2 5-2v6l-5 3Z"/><path fill="#FFD343" d="m12 12 6-3 6 3-6 3Zm0 3 5 2v7l-5-3Zm7 2 5-2v6l-5 3Z"/>',
 'python-build': '<path fill="#3776AB" d="M1 5 12 0l11 5-11 5Zm0 3 10 5v11L1 19Zm12 5 10-5v11l-10 5Z"/><path fill="#FFD343" d="m6 2 4-2 11 5-4 2Z"/>',
 'python-version': '<path fill="#3776AB" d="M3 0h12l6 6v18H3Zm12 2v6h6Z"/><path fill="#FFD343" d="m7 13 3 3 7-7 2 2-9 9-5-5Z"/>',
 'pip': '<path fill="#3776AB" d="M0 6 12 0l12 6-12 6Zm0 3 10 5v10L0 19Zm14 5 10-5v10l-10 5Z"/><path fill="#FFD343" d="M8 15h8v3H8Zm2-3h4v9h-4Z"/>',
 'tox': '<path fill="#B6D957" d="M7 0h10v3h-2v5l8 12q2 4-3 4H4q-5 0-3-4L9 8V3H7Zm5 9L7 17h10Z"/><path fill="#3776AB" d="M6 19h12l2 3H4Z"/>',
 'mypy': '<path fill="#2A80B9" d="M0 2h8l4 7 4-7h8v20h-6V10l-6 10-6-10v12H0Z"/><path fill="#FFD343" d="M16 19h8v5h-8Z"/>',
 'jupyter': '<path fill="#F37726" d="M1 8a12 12 0 0 1 22 0C17 4 7 4 1 8Zm0 8c6 4 16 4 22 0a12 12 0 0 1-22 0Z"/><circle cx="19" cy="2" r="2" fill="#9E9E9E"/><circle cx="4" cy="22" r="2" fill="#616161"/>',
 'django': '<path fill="#44B78B" d="M11 0h6v18H9C-3 18-3 5 9 5h2Zm0 10H9c-4 0-4 3 0 3h2ZM19 5h5v13q0 6-8 6v-5q3 0 3-3Zm0-5h5v3h-5Z"/>',
 'fastapi': '<circle cx="12" cy="12" r="12" fill="#009688"/><path fill="white" d="M13 2 5 14h6l-1 8 9-13h-7Z"/>',
 'prettier': ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="3" rx=".7" fill="{c}"/>' for x,y,w,c in [(0,1,6,'#56B3B4'),(8,1,16,'#EA5E5E'),(0,7,12,'#F7BA3E'),(14,7,7,'#BF85BF'),(0,13,5,'#EA5E5E'),(7,13,17,'#56B3B4'),(0,19,15,'#BF85BF'),(17,19,7,'#F7BA3E')]),
 'postcss': '<path fill="#DD3A0A" d="M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24Zm0 4a8 8 0 1 1 0 16 8 8 0 0 1 0-16Z"/><path fill="#DD3A0A" d="m7 7 11 5-11 5v-4l6-1-6-1Z"/>',
 'less': '<path fill="#4C9BD6" d="M7 2H4v6q0 2-3 2v4q3 0 3 2v6h3v-8l-3-2 3-2Zm10 0h3v6q0 2 3 2v4q-3 0-3 2v6h-3v-8l3-2-3-2Z"/>',
}

# Both halves use the same silhouette. The wider gap and eye holes stay
# visible at Explorer size without gradients or a cast shadow.
PYTHON_HALF = (
    'M7 6.25V5.5Q7 2 10.5 2h3Q17 2 17 5.5V8q0 3.35-3.35 3.35h-4.5'
    'A3.5 3.5 0 0 0 5.65 14.85V17H5.4Q2 17 2 13.6v-2.7Q2 7.5 5.4 7.5H12V6.25Z'
    'M10 3.55a1.05 1.05 0 1 0 0 2.1 1.05 1.05 0 1 0 0-2.1Z'
)


def render(name, fit, shape, letters, letter_bounds):
    box=(2,2,20,20)
    if name == 'python':
        return (
            '<g data-role="file-glyph" data-safe-box="2 2 20 20" fill-rule="evenodd">'
            f'<path fill="#409BE6" d="{PYTHON_HALF}"/>'
            f'<path fill="#FFCE45" transform="rotate(180 12 12)" d="{PYTHON_HALF}"/></g>'
        )
    if name in SOURCES and name not in CUSTOM:
        source=SOURCES[name]
        body=artwork(source)
        # Replace the outer tile contour only. Keep all letter paths, paint
        # and fit transforms intact, including the separate TS variants.
        if name == 'typescript':
            body = body.replace('M1.5 63.91v62.5h125v-125H1.5z',
                'M1.5 63.91v48.5a14 14 0 0 0 14 14h97a14 14 0 0 0 14-14'
                'v-97a14 14 0 0 0-14-14h-97a14 14 0 0 0-14 14Z', 1)
        if name == 'javascript':
            body = body.replace('M1.408 1.408h125.184v125.185H1.408z',
                'M15.408 1.408h97.184a14 14 0 0 1 14 14v97.185'
                'a14 14 0 0 1-14 14H15.408a14 14 0 0 1-14-14V15.408'
                'a14 14 0 0 1 14-14Z', 1)
        if source=='astro':
            body=body.replace('#000014','#F4F5FA').replace('#150426','#DCE3F0')
        if source=='nuxtjs':
            body=body.replace('#2f495e','#7CBAAD')
        if source=='pnpm':
            body=body.replace('#4e4e4e','#A4ACB8')
        # Keep the recognizable emblem large; entry/declaration variants use a
        # separate filled corner marker, never a panel behind the whole logo.
        if name in ('react-ts','vue-index','declaration','tsconfig'):
            glyph=fit(body,BOUNDS[source],(2,2,17,17))
            color={'react-ts':'#3178C6','vue-index':'#42B883','declaration':'#3178C6','tsconfig':'#3178C6'}[name]
            marker = '<path d="m18 15 5 4-5 4Z"/>' if name=='vue-index' else '<path d="M16 16h7v7h-7Z"/>'
            if name=='tsconfig': marker='<path d="m19.5 15 4.5 2.5v5L19.5 25 15 22.5v-5Zm0 3-2 1v2l2 1 2-1v-2Z"/>'
            glyph+=f'<g fill="{color}">{fit(marker,(15,15,9,10),(16,16,6,6))}</g>'
        else: glyph=fit(body,BOUNDS[source],box)
        return f'<g data-role="file-glyph" data-safe-box="2 2 20 20">{glyph}</g>'
    if name in CUSTOM:
        return '<g data-role="file-glyph" data-safe-box="2 2 20 20">'+fit(CUSTOM[name],BOUNDS.get('custom-'+name,(0,0,24,24)),box)+'</g>'
    return None
