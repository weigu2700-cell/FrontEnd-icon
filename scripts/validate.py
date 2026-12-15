#!/usr/bin/env python3
"""验证资源引用完整性及 VS Code 匹配优先级。"""
from pathlib import Path
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
count = 0

for variant in ['blue', 'yellow']:
    theme = json.loads(
        (ROOT / 'themes' / f'{variant}-icon-theme.json').read_text()
    )
    definitions = theme['iconDefinitions']

    # ---- 验证 SVG 资源 ----
    for name, definition in definitions.items():
        asset = (ROOT / 'themes' / definition['iconPath']).resolve()
        assert asset.is_relative_to(ROOT), name

        svg = ET.parse(asset).getroot()
        assert svg.attrib['viewBox'] == '0 0 24 24', name
        assert not any(
            n.tag.split('}')[-1] in ['script', 'text', 'image', 'foreignObject']
            for n in svg.iter()
        ), name

    # ---- 验证别名引用 ----
    for field in [
        'fileNames', 'fileExtensions', 'languageIds',
        'folderNames', 'folderNamesExpanded',
    ]:
        for alias, icon in theme[field].items():
            assert icon in definitions, (field, alias, icon)
            assert alias == alias.lower() and '*' not in alias, alias

    for field, aliases in theme['light'].items():
        for alias, icon in aliases.items():
            assert icon in definitions and icon.endswith('-light'), (field, alias)
    assert theme['light']['fileNames']['.ruff.toml'] == 'file-ruff-light'
    assert theme['light']['fileExtensions']['astro'] == 'file-astro-light'

    # ---- 验证默认图标 ----
    for field in [
        'file', 'folder', 'folderExpanded',
        'rootFolder', 'rootFolderExpanded',
    ]:
        assert theme[field] in definitions

    # ---- 文件名解析函数 ----
    def resolve(filename):
        """模拟 VS Code 图标解析优先级：精确文件名 > 扩展名 > 默认。"""
        filename = filename.lower()
        if filename in theme['fileNames']:
            return theme['fileNames'][filename]
        parts = filename.split('.')
        for i in range(1, len(parts)):
            suffix = '.'.join(parts[i:])
            if suffix in theme['fileExtensions']:
                return theme['fileExtensions'][suffix]
        return theme['file']

    # ---- 代表性测试用例 ----
    cases = {
        'app.ts': 'typescript',
        'AGENTS.md': 'ai-agent', 'CLAUDE.md': 'ai-agent', 'agent.py': 'ai-agent',
        'review.agent.md': 'ai-agent', 'SKILL.md': 'ai-skill',
        'review.prompt.md': 'ai-prompt', 'python.instructions.md': 'ai-prompt',
        '.mcp.json': 'ai-mcp', 'mcp_server.py': 'ai-mcp',
        'langgraph.json': 'ai-agent-flow', 'crewai.yaml': 'ai-agent-flow',
        'Dockerfile': 'docker', 'Containerfile': 'docker', '.dockerignore': 'docker',
        'compose.yaml': 'docker', 'compose.yml': 'docker',
        'docker-compose.yaml': 'docker', 'docker-compose.yml': 'docker',
        'app.js': 'javascript',
        'App.tsx': 'react-ts',
        'App.jsx': 'react',
        'App.vue': 'vue',
        'main.py': 'python-entry', 'types.pyi': 'python',
        'pyproject.toml': 'python-project', 'requirements.txt':'python-deps',
        'requirements-dev.in':'python-deps', 'constraints.txt':'python-deps',
        'user_service.py':'python-service', 'order_service.py':'python-service',
        'user_repository.py':'python-repository', 'repository.py':'python-repository',
        'tools_model.py':'python-model', 'user_schema.py':'python-schema',
        'user_router.py':'python-router', 'dependencies.py':'python-dependency',
        'jwt_auth.py':'python-auth', 'celery_app.py':'python-task',
        'test_user_service.py':'python-test', '__init__.py':'python-package',
        'settings.py':'python-config', 'exceptions.py':'python-exception',
        'asgi.py':'python-entry', 'wsgi.py':'python-entry',
        'script.py':'python', 'config.yaml':'yaml', '.env.local':'env',
        'setup.py':'python-build', 'setup.cfg':'python-build',
        '.python-version':'python-version', 'uv.lock':'uv', 'uv.toml':'uv',
        'poetry.lock':'poetry', 'poetry.toml':'poetry', 'ruff.toml':'ruff',
        '.ruff.toml':'ruff', 'pytest.ini':'pytest', 'conftest.py':'python-test',
        'tox.ini':'tox', 'mypy.ini':'mypy', 'Pipfile.lock':'pip',
        'notebook.ipynb':'jupyter', 'manage.py':'django',
        'hatch.toml':'hatch', 'pdm.lock':'pdm', 'cookiecutter.json':'cookiecutter',
        'copier.yml':'cookiecutter', 'environment.yml':'conda',
        'main.java':'java', 'src.go':'go', 'nuxt.config.ts':'nuxt',
        'eslint.config.ts':'eslint', 'prettier.config.js':'prettier',

        'Main.kt': 'kotlin', 'build.kts': 'kotlin',
        'main.rs': 'rust', 'Cargo.toml': 'rust', 'main.go': 'go',
        'data.json': 'json',
        '.env': 'env',
        '.env.production': 'env',
        '.env.development.local': 'env',
        'env.d.ts': 'declaration',
        'Screen.ets': 'arkts',
        'main.dart': 'dart',
        'pubspec.yaml': 'flutter',
        'pubspec.lock': 'flutter',
        'oh-package.json5': 'harmony',
        'hvigorfile.ts': 'harmony',
        'App.test.tsx': 'test',
        'vite.config.ts': 'vite',
        'package.json': 'npm',
        'unknown.xyz': 'default',
        'index.vue': 'vue-index',
        'Index.vue': 'vue-index',
        'button.vue': 'vue',
        'purchase.ts': 'business-purchase',
        'purchaseOrder.ts': 'business-purchase',
        '采购.ts': 'business-purchase',
        'inventory.js': 'business-inventory',
        'workOrder.ets': 'business-workorder',
        'production.dart': 'business-production',
        'finance.vue': 'business-finance',
        'purchase.service.ts': 'business-purchase',
        'customer.api.ts': 'business-customer',
        'session.api.ts': 'business-api',
        'user.service.ts': 'business-services',
        'session.store.ts': 'business-store',
        'user.dto.ts': 'business-types',
        'session.guard.ts': 'business-auth',
        'useAuth.ts': 'business-auth',
        'purchase.test.ts': 'test',
        'purchase.d.ts': 'declaration',
        'store.spec.ts': 'test',
        'project.config.ts': 'business-config',
        'inventory-report.ts': 'typescript',
        'unknown.service.worker.ts': 'typescript',
    }

    for filename, expected in cases.items():
        result = resolve(filename)
        assert result == 'file-' + expected, (filename, result)
        count += 1

    # ---- 文件夹别名测试 ----
    folder_cases = {
        'app': 'app', 'src': 'source', '.agents': 'ai-agent',
        'skills': 'ai-skill', 'prompts': 'ai-prompt', 'mcp': 'ai-mcp',
        'agent_workflows': 'ai-agent-flow', 'repos': 'py-repositories',
        '采购': 'purchase',
        'purchaseOrders': 'purchase',
        'work-order': 'workorder',
        'work_order': 'workorder',
        'workOrders': 'workorder',
        'BOM': 'bom',
        'MRP': 'planning',
        '生产': 'production',
        '仓库': 'warehouse',
        'quality': 'quality',
        '设备': 'equipment',
        '财务': 'finance',
        'components': 'components',
    }

    for alias, expected in folder_cases.items():
        assert theme['folderNames'][alias.lower()] == 'folder-' + expected
        assert (
            theme['folderNamesExpanded'][alias.lower()]
            == 'folder-' + expected + '-open'
        )
        count += 1

    # Native parent-aware extension matching supplements common exact names.
    for directory, role in [('services','service'), ('repositories','repository'),
                            ('schemas','schema'), ('routers','router'),
                            ('dependencies','dependency'), ('workers','task')]:
        assert theme['fileExtensions'][directory+'/py'] == 'file-python-'+role
    assert theme['folderNames']['.venv'] == 'folder-py-env'
    assert theme['folderNames']['__pycache__'] == 'folder-py-cache'
    assert theme['folderNames']['repositories'] == 'folder-py-repositories'

    # ---- 主题级默认值 ----
    assert theme['folder'] == 'folder-' + variant
    assert theme['folderExpanded'] == 'folder-' + variant + '-open'
    assert theme['hidesExplorerArrows'] is False

# ---- 验证 package.json ----
package = json.loads((ROOT / 'package.json').read_text())
assert 'main' not in package and 'activationEvents' not in package
assert len(package['contributes']['iconThemes']) == 3
assert any(t['id'] == 'forge-icons-normal' for t in package['contributes']['iconThemes'])

# Normal uses layered symbols for common directories and a plain blue fallback.
normal = json.loads((ROOT / 'themes/normal-icon-theme.json').read_text())
for mapping in (normal, normal['light'], normal['highContrast']):
    for field in ('rootFolderNames', 'rootFolderNamesExpanded'):
        assert not mapping.get(field), field
    assert mapping['folder'] == mapping['rootFolder'] == 'folder-blue'
    assert mapping['folderExpanded'] == mapping['rootFolderExpanded'] == 'folder-blue-open'
    for field in ('fileExtensions', 'fileNames', 'languageIds'):
        for alias, icon in mapping.get(field, {}).items():
            assert icon in normal['iconDefinitions'], (alias, icon)
# Closed/open and dark/light variants must resolve to the same role, even
# when the role also has a file icon. Keep root and unknown folders plain.
folder_names = normal['folderNames']
for name, role in {
    'src': 'source', 'components': 'components', 'app': 'app', 'hooks': 'hooks',
    'composables': 'hooks', 'modules': 'module', 'services': 'service',
    'routes': 'routes', 'stores': 'state', 'repos': 'repository',
    'api': 'api', 'controllers': 'controller', 'tests': 'test', '.github': 'workflow',
    'node_modules': 'node', '.venv': 'env', '配置': 'config', '组件': 'components',
}.items():
    assert folder_names[name] == 'folder-' + role, name
assert 'unknown-directory' not in folder_names
for light, mapping in ((False, normal), (True, normal['light'])):
    assert mapping['folderNames'].keys() == mapping['folderNamesExpanded'].keys() == folder_names.keys()
    for alias, key in folder_names.items():
        assert alias == alias.lower() and '*' not in alias, alias
        for field, suffix in (('folderNames', ''), ('folderNamesExpanded', '-open')):
            icon = key + suffix + ('-light' if light else '')
            assert mapping[field][alias] == icon, (field, alias, icon)
            definition = normal['iconDefinitions'][icon]
            assert definition['iconPath'] == f'../assets/normal-folders/{icon}.svg', icon
for key in set(folder_names.values()):
    for suffix in ('', '-light'):
        closed, opened = [
            ET.parse(ROOT / 'assets/normal-folders' / f'{key}{state}{suffix}.svg')
            for state in ('', '-open')
        ]
        assert closed.find(".//*[@data-role='folder-front']").get('d') != opened.find(".//*[@data-role='folder-front']").get('d')
        assert ET.tostring(closed.find(".//*[@data-role='business-motif']")) == ET.tostring(opened.find(".//*[@data-role='business-motif']"))
print(f'PASS: Normal has {len(set(folder_names.values()))} folder designs for {len(folder_names)} aliases in four states')
for icon, definition in normal['iconDefinitions'].items():
    asset = (ROOT / 'themes' / definition['iconPath']).resolve()
    assert asset.is_relative_to(ROOT) and asset.is_file(), icon
    svg = ET.parse(asset).getroot()
    assert not any(n.tag.split('}')[-1] in ('script', 'foreignObject') for n in svg.iter()), icon

# The generic YAML icon must never override Docker Compose on light surfaces.
for variant in ('blue', 'yellow', 'normal'):
    data = json.loads((ROOT / 'themes' / f'{variant}-icon-theme.json').read_text())
    for field in ('fileNames', 'fileExtensions', 'languageIds'):
        for alias, icon in data[field].items():
            if icon in ('docker', 'file-docker'):
                light_icon = data['light'][field][alias]
                assert data['iconDefinitions'][icon]['iconPath'] == '../icons/file-docker.svg'
                assert data['iconDefinitions'][light_icon]['iconPath'] == '../icons/file-docker-light.svg'

def resolve_normal(filename):
    directory, _, filename = filename.lower().rpartition('/')
    parent = directory.split('/')[-1]
    if parent and f'{parent}/{filename}' in normal['fileNames']:
        return normal['fileNames'][f'{parent}/{filename}']
    if filename in normal['fileNames']:
        return normal['fileNames'][filename]
    parts = filename.split('.')
    for i in range(1, len(parts)):
        suffix = '.'.join(parts[i:])
        if parent and f'{parent}/{suffix}' in normal['fileExtensions']:
            return normal['fileExtensions'][f'{parent}/{suffix}']
        if suffix in normal['fileExtensions']:
            return normal['fileExtensions'][suffix]
    return normal['file']

for filename, expected in {
    'config.json':'normal-json', 'data.jsonc':'normal-json', 'data.json5':'normal-json',
    'config.yaml':'normal-yaml', 'config.yml':'normal-yaml', 'config.toml':'normal-toml',
    '.env':'normal-env', '.env.local':'normal-env', '.env.production.local':'normal-env',
    'package.json':'normal-package', 'pyproject.toml':'normal-pyproject',
    'config.ini':'normal-settings', 'config.xml':'normal-xml', 'app.lock':'normal-lock',
    'user.schema.json':'normal-schema', 'oh-package.json5':'file-harmony',
    'Dockerfile.dev':'docker', '.dockerignore':'docker', 'compose.override.yaml':'docker',
    'requirements-dev.txt':'normal-requirements', 'requirements.txt':'normal-requirements', 'compose.yaml':'docker', 'tsconfig.json':'normal-tsconfig',
    'tsconfig.build.json':'normal-tsconfig', 'jsconfig.json':'normal-jsconfig',
    'vite.config.ts':'vite', 'uv.lock':'uv', 'user_service.py':'file-python',
    'cart.store.ts':'normal-store', 'user.service.ts':'normal-service',
    'users.routes.ts':'normal-route', 'route.ts':'normal-route',
    'router.tsx':'normal-route', 'store.ts':'normal-store', 'user.repository.ts':'normal-repository', 'auth.guard.ts':'normal-guard',
    'product.resolver.ts':'graphql', 'middleware.ts':'routing', '+page.server.ts':'file-svelte',
    'vitest.integration.config.ts':'vitest', 'user.service.spec.ts':'normal-spec',
    'hooks/useCart.ts':'normal-hook', 'hooks/useCart.spec.ts':'normal-spec',
    'composables/useFetch.ts':'normal-hook', 'plugins/db.ts':'normal-plugin',
    'plugins/db.d.ts':'file-declaration', 'src/app/layout.tsx':'normal-layout',
    'src/app/page.tsx':'normal-page', 'users.interceptor.ts':'normal-interceptor',
    'app.module.ts':'normal-module', 'users.module.ts':'normal-module', 'nest-cli.json':'nest',
    'app.controller.ts':'normal-controller', 'app.controller.spec.ts':'normal-spec',
    'app.service.ts':'normal-service', 'errors.filter.ts':'normal-filter',
    'validation.pipe.ts':'normal-pipe', 'auth.plugin.ts':'normal-plugin',
    'vitest.config.e2e.ts':'vitest', 'Button.module.css':'file-css',
    'Card.module.scss':'file-scss', 'main.ts':'file-typescript', 'main.js':'file-javascript',
    'main.mts':'file-typescript', 'main.cjs':'file-javascript',
    'index.vue':'file-vue-index', 'unknown.unrecognized':'file', 'Index.ets':'file-arkts',
}.items():
    assert resolve_normal(filename) == expected, (filename, resolve_normal(filename))
assert normal['fileNames']['app/page.tsx'] == 'normal-page'
assert normal['fileNames']['app/layout.tsx'] == 'normal-layout'
for ext in ('json', 'jsonc', 'yaml', 'yml', 'toml', 'env', 'ini'):
    icon = normal['fileExtensions'][ext]
    assert normal['light']['fileExtensions'][ext] == icon + '-light'
    assert normal['iconDefinitions'][icon]['iconPath'].startswith('../assets/normal/')
python_svg = ET.parse(ROOT / 'icons/file-python.svg').getroot()
assert not any(node.tag.endswith(('Gradient', 'filter')) for node in python_svg.iter())
forge = json.loads((ROOT / 'themes/blue-icon-theme.json').read_text())
for filename, original in {
    'main.ts':'typescript', 'main.js':'javascript', 'App.vue':'vue',
    'index.vue':'vue-index', 'App.jsx':'react', 'App.tsx':'react-ts',
    'script.py':'python', 'main.go':'go', 'Main.java':'java', 'main.dart':'dart',
    'lib.d.ts':'declaration', 'component.svelte':'svelte', 'page.astro':'astro',
    'nuxt.config.ts':'nuxt', 'next.config.js':'next',
}.items():
    icon = resolve_normal(filename)
    assert normal['iconDefinitions'][icon] == forge['iconDefinitions']['file-' + original], filename
assert normal['light']['fileExtensions']['astro'] == 'file-astro-light'
assert normal['iconDefinitions']['file-astro-light'] == forge['iconDefinitions']['file-astro-light']
print('PASS: original Forge language/framework assets, Material configs and default blue folders')

print(
    f'PASS: {count} file/folder matching checks; '
    f'all {len(definitions)} SVGs and both themes validated.'
)
# Role separation and readable comment contrast against the actual editor surface.
theme = json.loads((ROOT/'themes/forge-one-dark-refined-color-theme.json').read_text())
def luminance(color):
    rgb=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    linear=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in rgb]
    return sum(v*w for v,w in zip(linear,[.2126,.7152,.0722]))
def contrast(a,b):
    values=sorted([luminance(a),luminance(b)])
    return (values[1]+.05)/(values[0]+.05)
bg=theme['colors']['editor.background']
for role, spec in theme['semanticTokenColors'].items():
    assert contrast(spec['foreground'],bg)>=4.5, (role,spec)
assert theme['semanticHighlighting'] is True
for left,right in [('enum','comment'),('enumMember','variable'),('function','parameter'),('class','function'),('property','variable')]:
    assert theme['semanticTokenColors'][left] != theme['semanticTokenColors'][right],(left,right)
assert package['contributes']['themes'][0]['path']=='./themes/forge-one-dark-refined-color-theme.json'
print('PASS: semantic roles remain distinct; all semantic foregrounds meet 4.5:1 contrast against editor background.')

upstream=json.loads((ROOT/'assets/upstream/OneDark-Pro.json').read_text())
assert len(theme['tokenColors'])>=len(upstream['tokenColors'])
for baseline, current in zip(upstream['tokenColors'],theme['tokenColors']):
    assert baseline.get('scope')==current.get('scope'), baseline.get('name')
for key,value in upstream['semanticTokenColors'].items():
    if key!='enumMember':assert theme['semanticTokenColors'][key]==value,key
assert theme['colors']['editor.background'].lower()=='#282c34'
assert theme['semanticTokenColors']['function']['foreground']=='#61AFEF'
assert theme['semanticTokenColors']['enumMember']['foreground']=='#56B6C2'
assert theme['name']=='Forge One Dark Refined'
print('PASS: all 275 upstream One Dark Pro scope rules and language-specific semantic overrides retained.')

def check_light(file, editor, warm):
    light = json.loads((ROOT/'themes'/file).read_text())
    assert light['type']=='light' and light['semanticHighlighting'] is True
    assert any(c['uiTheme']=='vs' and c['label']==light['name'] for c in package['contributes']['themes'])
    inks=[rule['settings']['foreground'] for rule in light['tokenColors'] if 'foreground' in rule['settings']]
    inks.extend(rule['foreground'] for rule in light['semanticTokenColors'].values())
    for surface in ['editor.background','editor.selectionBackground','editorHoverWidget.background','editor.lineHighlightBackground']:
        ratio=min(contrast(ink,light['colors'][surface]) for ink in inks)
        assert ratio >= (6.0 if surface == 'editor.background' else 4.5), (surface,ratio)
        print(f'PASS: {light["name"]} syntax contrast on {surface}: {ratio:.2f}:1 minimum')
    assert light['colors']['editor.background'] == editor
    for surface in ('sideBar.background','activityBar.background','editor.lineHighlightBackground',
                    'editorHoverWidget.background','editorBracketMatch.background','editor.inactiveSelectionBackground'):
        # Surfaces share one faint cast (cool or warm) with low chroma.
        r,g,b=(int(light['colors'][surface][i:i+2],16) for i in (1,3,5))
        if warm: r,b=b,r
        assert r <= g <= b and b - r <= 14, (surface,light['colors'][surface])
    for rule in light['tokenColors']:
        scopes=rule.get('scope', [])
        if isinstance(scopes,str):
            scopes=[scope.strip() for scope in scopes.split(',')]
        assert not {'meta.function-call', 'meta.function-call.python'}.intersection(scopes), rule['name']
    for left,right in [('function','parameter'),('enumMember','enum'),('comment','variable')]:
        assert light['semanticTokenColors'][left] != light['semanticTokenColors'][right]
    assert len(light['tokenColors'])>=len(theme['tokenColors'])
    assert light['semanticTokenColors']['property']==light['semanticTokenColors']['parameter']
    assert light['semanticTokenColors']['function']==light['semanticTokenColors']['method']
    for variant in ['blue','yellow']:
        icon_theme=json.loads((ROOT/'themes'/f'{variant}-icon-theme.json').read_text())
        assert icon_theme['light']['fileNames']['agents.md']=='file-ai-agent-light'

    # Check the composed surface: word-level diff tint sits on the line tint.
    def composite(overlay, base):
        assert len(overlay)==9 and len(base)==7
        alpha=int(overlay[7:9],16)/255
        return '#' + ''.join(f'{round(int(overlay[i:i+2],16)*alpha+int(base[i:i+2],16)*(1-alpha)):02X}' for i in (1,3,5))
    for kind in ('inserted','removed'):
        colors=light['colors']
        line=composite(colors[f'diffEditor.{kind}LineBackground'], colors['editor.background'])
        word=composite(colors[f'diffEditor.{kind}TextBackground'], line)
        ratio=min(contrast(ink,surface) for ink in inks for surface in (line,word))
        assert ratio>=4.5,(kind,ratio)
        print(f'PASS: {light["name"]} syntax contrast on {kind} diff lines/words: {ratio:.2f}:1 minimum')

    # Unused hints use a border and never lower the contrast of their glyphs.
    assert light['colors']['editorUnnecessaryCode.opacity']=='#000000FF'
    assert light['colors']['editorUnnecessaryCode.border']
    python_ink=light['semanticTokenColors']
    assert python_ink['variable:python']['foreground']==light['colors']['editor.foreground']
    assert python_ink['variable:python']!=python_ink['variable']
    assert python_ink['class:python']!=python_ink['variable:python']
    print(light['name']+': PASS: unused glyphs keep full opacity; Python variables and types remain distinct')

check_light('forge-daylight-color-theme.json', '#FFFFFF', warm=False)
check_light('forge-daylight-claude-color-theme.json', '#FAF9F5', warm=True)
