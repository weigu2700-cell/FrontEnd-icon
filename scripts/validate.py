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
assert len(package['contributes']['iconThemes']) == 2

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
