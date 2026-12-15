"""Layered symbols for Normal. The 14-unit foreground stays fixed as the tab opens."""

# Each pair is (tab, front, symbol, highlight) on dark and light surfaces.
PALETTE = {
    'blue':   (('#23538F','#3275C4','#89DEFF','#D0F4FF'), ('#5497DD','#A4D2FF','#1257BA','#1375E3')),
    'iris':   (('#4B419D','#6859CE','#D4B4FF','#F1E4FF'), ('#8771DA','#CBC1FF','#5730B5','#8150DF')),
    'aqua':   (('#146379','#198AA2','#84F2FA','#D1FBFF'), ('#44A1BE','#9DDDEB','#006482','#008BA0')),
    'mint':   (('#126456','#178976','#78F4C8','#C4FFEB'), ('#32A788','#98E2C7','#006348','#008763')),
    'gold':   (('#995129','#C76A2F','#FFE477','#FFF2BF'), ('#E59841','#FFDA92','#99420B','#C65E10')),
    'rose':   (('#983557','#C6456A','#FFABB4','#FFE1DF'), ('#DB687F','#FFB8C4','#A51044','#D1395F')),
    'slate':  (('#384E6B','#526C92','#B4D0EE','#EDF6FF'), ('#8099B9','#C4D5E9','#304E73','#537597')),
    'leaf':   (('#366235','#508242','#B8F486','#E2FFC4'), ('#73AA56','#C2E99E','#295E21','#438420')),
}

# Motifs are drawn for the Explorer's 16px grid. Use filled shapes, never strokes.
def path(d, tone='ink'):
    return f'<path fill="{tone}" fill-rule="evenodd" d="{d}"/>'


def dot(x, y, r, tone='shine'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{tone}"/>'


def tile(x, y, w, h, tone='ink', r=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{tone}"/>'


# key: palette, exact directory names, vector in a local 14×14 view.
FOLDERS = {
    'source': ('blue', 'src source sources 源码',
        path('M4.3 1.5 6.2 3.5 3 7 6.2 10.5 4.3 12.5.3 8Q-.5 7 .3 6Z','shine')
        + path('M9.7 1.5 13.7 6Q14.5 7 13.7 8L9.7 12.5 7.8 10.5 11 7 7.8 3.5Z')),
    'app': ('blue', 'app apps application applications 应用',
        tile(0,1,14,12,'ink',2) + path('M0 5V3Q0 1 2 1H12Q14 1 14 3V5Z','shine')
        + dot(2.4,3,1,'front') + dot(5.3,3,1,'front') + tile(2,7,3,4,'front',.6) + tile(6.5,7,5.5,4,'front',.6)),
    'components': ('iris', 'component components widgets ui partials 组件',
        tile(0,1,5.7,5.7) + tile(0,8.2,5.7,5.7) + tile(7.3,8.2,5.7,5.7)
        + path('M10.4 0 14 3.6 10.4 7.2 6.8 3.6Z','shine')),
    'pages': ('blue', 'pages page views view screens screen frontend front-end client web 页面 视图',
        path('M1.5 1.5Q1.5 0 3 0H8.5L12.5 4V12.5Q12.5 14 11 14H3Q1.5 14 1.5 12.5Z')
        + path('M8 0 12.5 4.5H9Q8 4.5 8 3.5Z','shine') + path('M3.5 6H10.5V8H3.5ZM3.5 9.5H8.5V11.5H3.5Z','front')),
    'layout': ('iris', 'layout layouts templates 布局',
        tile(0,0,14,4,'shine') + tile(0,5.5,4.5,8.5) + tile(6,5.5,8,8.5)),
    'hooks': ('aqua', 'hooks hook composables composable',
        path('M9 4H12V8.5A5.5 5.5 0 0 1 1 8.5V5.6L5.8 8.8H4A2.5 2.5 0 0 0 9 8.5Z')
        + dot(10.5,3.5,3.5) + dot(10.5,3.5,1.25,'front')),
    'state': ('iris', 'store stores state redux pinia zustand vuex 状态管理',
        path('M7 1A6 6 0 1 1 7 13A6 6 0 1 1 7 1M7 3.5A3.5 3.5 0 1 0 7 10.5A3.5 3.5 0 1 0 7 3.5')
        + dot(7,2.3,2.3) + dot(2.7,10,2.3) + dot(11.3,10,2.3)),
    'routes': ('mint', 'route routes router routers routing navigation 路由',
        path('M1.3 2H4V7Q5 6 7 6Q10 6 10 2H12.7Q12.7 8.5 7 8.5Q4 8.5 4 12H1.3Z')
        + dot(2.65,2.65,2.5) + dot(11.35,2.65,2.5) + dot(2.65,11.35,2.5)),
    'api': ('mint', 'api apis http requests clients sdk grpc 接口',
        path('M0 5.7 14 0 9 14 5.7 8.5Z','shine')
        + path('M5.7 8.5 14 0 9 14Z')),
    'service': ('gold', 'service services 服务',
        path('M6 0H12L9 5H14L3 14 5.5 8H.5Z') + path('M6 0H12L5.5 8H.5Z','shine')),
    'controller': ('blue', 'controller controllers handler handlers 控制器',
        path('M0 2.3H8V0L14 4.1 8 8V5.5H0Z','shine') + path('M14 11.7H6V14L0 9.9 6 6V8.5H14Z')),
    'module': ('rose', 'module modules feature features 模块',
        path('M7 0 13.5 3.3 7 6.6.5 3.3Z','shine') + path('M.5 4.9 6.3 7.9V14L.5 11ZM13.5 4.9V11L7.7 14V7.9Z')),
    'repository': ('aqua', 'repositories repository repos repo dao db database databases prisma drizzle sql 数据库',
        '<ellipse cx="7" cy="2.5" rx="6.5" ry="2.5" fill="shine"/>'
        + path('M.5 5Q7 8.2 13.5 5V8Q7 11.4.5 8ZM.5 9.6Q7 13 13.5 9.6V12.3Q7 15.7.5 12.3Z')),
    'types': ('blue', 'types typings type interfaces interface declarations @types protocols 类型',
        path('M.5 1H13.5V5H11V4H8.6V13H5.4V4H3V5H.5Z','shine')),
    'dto': ('iris', 'dto dtos schemas schema models model entities entity domain 模型',
        path('M1 0H9L13 4V14H1Z') + path('M9 0V4H13Z','shine')
        + path('M3 6H5V8H3ZM6.5 6H11V8H6.5ZM3 9.5H5V11.5H3ZM6.5 9.5H10V11.5H6.5Z','front')),
    'plugin': ('iris', 'plugins plugin extensions addons middlewares middleware 插件 中间件',
        path('M1 3H4A2.5 2.5 0 1 1 9 3H11V6A2.5 2.5 0 1 1 11 11V14H8A2.5 2.5 0 1 0 3 14H0V4Q0 3 1 3Z','shine')),
    'auth': ('gold', 'auth authentication authorization guards guard security permissions 权限 认证',
        path('M7 0 13 2V6Q13 11 7 14Q1 11 1 6V2Z') + path('M7 0V14Q1 11 1 6V2Z','shine')
        + path('M3.2 6.8 4.7 5.3 6.3 6.9 9.4 3.8 10.9 5.3 6.3 10Z','front')),
    'config': ('slate', 'config configs configuration settings .config 配置',
        path('M0 2.5H14V5H0ZM0 9H14V11.5H0Z') + dot(4,3.75,3.1) + dot(10,10.25,3.1)),
    'utils': ('gold', 'utils util utilities helpers helper tools toolkits 工具',
        path('M13.7 3.4A5 5 0 0 1 7.5 9.7L3.8 13.4A2.2 2.2 0 0 1 .6 10.2L4.3 6.5A5 5 0 0 1 10.6.3L7.4 3.5 10.5 6.6Z','shine') + dot(2.3,11.7,.95,'front')),
    'shared': ('iris', 'shared common commons core lib libs libraries 公共 通用',
        path('M0 8 7 11.5 14 8V10.6L7 14 0 10.6ZM0 4.5 7 8 14 4.5V7L7 10.4 0 7Z')
        + path('M0 3.5 7 0 14 3.5 7 7Z','shine')),
    'assets': ('rose', 'asset assets images image img media pictures photos res resources 资源 图片',
        tile(0,1,14,12,'shine',2) + dot(4,4.5,1.65,'front')
        + path('M1 11.5 4.8 7.5 6.5 9 10 5 13 9V11.5Z','front')),
    'styles': ('rose', 'styles style css scss sass less theme themes stylesheets tokens 样式 主题',
        path('M4 8 10.6.7A2 2 0 0 1 13.3 3.4L6 10Z','shine')
        + path('M0 13Q1.6 12 1.6 10A3 3 0 1 1 7.5 11Q7 15 0 13Z')),
    'public': ('aqua', 'public static www wwwroot public_html 静态资源',
        dot(7,7,7,'ink') + path('M1 6H13V8H1ZM6 1Q2 7 6 13H4Q0 7 4 1ZM8 1Q12 7 8 13H10Q14 7 10 1Z','front')),
    'icons': ('gold', 'icons icon svg symbols 图标',
        path('M7 0 9.2 4.5 14 5.3 10.5 8.8 11.4 13.7 7 11.5 2.6 13.7 3.5 8.8 0 5.3 4.8 4.5Z','shine')),
    'fonts': ('iris', 'fonts font typography 字体',
        path('M0 13 4.5 1H8L12.5 13H9L8.4 11H4L3.4 13ZM4.8 8.5H7.7L6.25 4Z','shine')),
    'test': ('mint', 'test tests testing __tests__ __mocks__ mocks mock fixtures specs spec e2e cypress playwright 测试',
        path('M3.5 0H10.5V2.5H10V5L13.7 11.4Q15 14 12 14H2Q-1 14 .3 11.4L4 5V2.5H3.5Z','shine')
        + path('M2.5 8Q5 6.5 7 8T11.5 8L13.7 11.4Q15 14 12 14H2Q-1 14 .3 11.4Z')),
    'docs': ('blue', 'doc docs documentation wiki guides 文档',
        path('M0 1Q3 0 6.2 2V13Q3 11 0 12Z','shine') + path('M14 1Q11 0 7.8 2V13Q11 11 14 12Z')),
    'scripts': ('slate', 'scripts script bin cli commands 脚本',
        path('M0 3 2 1 8 7 2 13 0 11 4 7Z','shine') + tile(7,10,7,2.8)),
    'packages': ('gold', 'packages package workspaces workspace 包',
        path('M.5 4 7 7.5 13.5 4V10.5L7 14 .5 10.5Z') + path('M.5 3 7 0 13.5 3 7 6.3Z','shine')
        + path('M4 2 5.7 1.2 12 4.6V8.5L10 9.6V5.2Z','front')),
    'node': ('leaf', 'node_modules .pnpm .yarn',
        path('M7 0 13.4 3.5V10.5L7 14 .6 10.5V3.5Z') + path('M3.5 10V4H5.5L8.4 7.2V4H10.5V10H8.5L5.6 6.8V10Z','front')),
    'build': ('slate', 'dist build out output .output .next .nuxt target 构建',
        path('M1 1H13V4.2H1ZM2 6H12V13H2Z') + tile(5,7.5,4,1.8,'front',.5)),
    'git': ('rose', '.git',
        path('M7 0 14 7 7 14 0 7Z') + path('M4.3 2.7 9.7 8.1 11 6.8 5.6 1.4Z M6 4H8V11H6Z','front') + dot(7,10,1.5,'front')),
    'editor': ('blue', '.vscode .vscode-test .cursor .idea .zed',
        path('M0 2H14V11H8V12H11V14H3V12H6V11H0ZM2 4V9H12V4Z','shine')),
    'workflow': ('slate', '.github workflows .gitlab .circleci ci',
        tile(0,0,6,6,'shine') + tile(8,8,6,6) + path('M3 5H5V9H10V11H3Z')),
    'server': ('slate', 'server servers backend back-end infrastructure infra 后端',
        tile(0,0,14,6,'shine',1.5) + tile(0,8,14,6,'ink',1.5)
        + dot(3,3,1.25,'front') + dot(3,11,1.25,'front')),
    'i18n': ('aqua', 'i18n l10n locales locale lang langs languages translations locales-zh 国际化',
        path('M0 0H14V10H8L3 14V10H0Z','shine')
        + path('M2 2H12V4H2ZM2 6H9V8H2Z','front')),
    'constant': ('gold', 'constants constant enums enum flags 常量 枚举',
        path('M1 0H4V14H1ZM5.5 1H14L11.5 5 14 9H5.5Z','shine')),
    'migration': ('mint', 'migrations migration alembic 迁移',
        path('M0 10H5V6H9V2H14V14H0Z') + path('M0 0H7V7L4.5 4.5 1.8 7.2 0 5.4 2.7 2.7Z','shine')),
    'cache': ('slate', '.cache cache __pycache__ .pytest_cache .mypy_cache .ruff_cache .turbo .vite 缓存',
        path('M1 0H13V2H12Q12 5 9 7Q12 9 12 12H13V14H1V12H2Q2 9 5 7Q2 5 2 2H1Z')
        + path('M4.5 2H9.5Q9.5 4 7 5.5Q4.5 4 4.5 2ZM4.5 12 7 9.5 9.5 12Z','front')),
    'env': ('leaf', 'venv .venv env .env envs environments environments.d .conda 环境',
        path('M13.8 0Q14 14 4.5 12L2 14 0 12 2.5 9.8Q1 1 13.8 0Z','shine')
        + path('M3 10 11 3 5 11Z','front')),
    'logs': ('slate', 'logs log logging 日志',
        path('M0 1H14V3.5H0ZM0 6H10V8.5H0ZM0 11H12V13.5H0Z','shine')),
    'agent': ('iris', 'agents agent .agents .claude .skills .codex .ai ai skills prompts 智能体',
        path('M6.2 1Q7.3 6.2 12.4 7.8Q7.3 9 6.2 14Q4.8 9 0 7.8Q4.8 6.2 6.2 1Z','shine')
        + path('M11.5 0 12.5 2 14 2.6 12.5 3.3 11.5 5.2 10.5 3.3 9 2.6 10.5 2Z')),
}

# Keep the tab visible above the foreground. The open front reveals a sheet.
SHELL = 'M1.5 5A2 2 0 0 1 3.5 3H8Q9 3 9.7 3.7L11.5 5.5H18.5Q20.5 5.5 20.5 7.5V18Q20.5 20 18.5 20H3.5Q1.5 20 1.5 18Z'
CLOSED = 'M1.5 7.5H19Q21 7.5 21 9.5V18Q21 20 19 20H3.5Q1.5 20 1.5 18Z'
OPEN = 'M1.5 18 3.8 11.3Q4.2 10 5.7 10H20.3Q22.3 10 21.8 11.8L19.5 20H3.5Q1.5 20 1.5 18Z'


def render(name, opened, light):
    palette, _, motif = FOLDERS[name]
    tab, front, ink, shine = PALETTE[palette][light]
    motif = motif.replace('"ink"', f'"{ink}"').replace('"shine"', f'"{shine}"').replace('"front"', f'"{front}"')
    paper = f'<g opacity=".52">{tile(3.5, 7.5, 14, 5, shine)}</g>' if opened else ''
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">\n'
        f'  <path data-role="folder-shell" fill="{tab}" d="{SHELL}"/>\n'
        f'  {paper}<path data-role="folder-front" fill="{front}" d="{OPEN if opened else CLOSED}"/>\n'
        f'  <g data-role="business-motif" transform="translate(8.5 8)">{motif}</g>\n'
        '</svg>\n'
    )


def configure(root, theme):
    folder = root / 'assets/normal-folders'
    folder.mkdir(exist_ok=True)
    for name, (_, aliases, _) in FOLDERS.items():
        for light, mapping in ((False, theme), (True, theme['light'])):
            for opened, field in ((False, 'folderNames'), (True, 'folderNamesExpanded')):
                key = 'folder-' + name + ('-open' if opened else '') + ('-light' if light else '')
                file = folder / (key + '.svg')
                file.write_text(render(name, opened, light))
                theme['iconDefinitions'][key] = {'iconPath': '../' + file.relative_to(root).as_posix()}
                names = mapping.setdefault(field, {})
                for alias in aliases.split():
                    if alias in names:
                        raise ValueError(f'Duplicate Normal folder alias: {alias}')
                    names[alias] = key
