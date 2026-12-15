# Forge Icons · Frontend, Python & ERP

为 VS Code 提供透明语言图标、Python 后端职责图标、Layered 业务目录，以及基于 One Dark Pro 改良的代码配色。

[![Version](https://img.shields.io/badge/version-1.12.0-blue.svg)](package.json)
[![VS Code](https://img.shields.io/badge/VS%20Code-%5E1.80.0-007ACC.svg)](https://code.visualstudio.com/)
[![Icons](https://img.shields.io/badge/icons-535%20SVG-orange.svg)](#新版预览)
[![License](https://img.shields.io/badge/license-see%20notices-lightgrey.svg)](THIRD-PARTY-NOTICES.txt)

> **独立第三方项目，非任何技术品牌的官方产品。** 原创代码、第三方图形、商标、字体与衍生配色分别适用各自条件。下载、个人使用或免责声明本身均不构成第三方授权；使用和再分发前请阅读[完整免责声明](#免责声明)、[第三方声明](THIRD-PARTY-NOTICES.txt)与[素材检查记录](ICON-LICENSE-AUDIT.md)。

## Normal · TS 全栈文件与目录图标

在「首选项：文件图标主题」选择 **Forge Icons · Normal**，对应设置为 `"workbench.iconTheme": "forge-icons-normal"`。

Normal 保留原本 Forge 的语言与框架图标，包括 TS / JS、Vue / index.vue、React、Python、Go、Java、Dart 等。配置文件采用双色实心图形。文件名匹配规则和部分工具图标来自 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) **5.40.0**。常用目录使用分层实心图标，其他目录和项目根目录保留蓝色文件夹。另补充 ArkTS / HarmonyOS 以及常见 `.env.*` 名称。

Normal 提供 17 个 TS 全栈职责图标和 13 个配置图标，其中 19 个配有浅色版。模块使用立方体，控制器使用双向箭头，服务使用闪电。状态管理用环形节点，数据仓库用分层圆柱。Next 的 `app/page.tsx`、SvelteKit 的 `+page.server.ts` 以及 Vitest 分环境配置也有对应图标。普通 TS / JS 文件使用原版 Forge Logo。

本项目随包内置所用的 Material SVG 和静态规则，支持深浅色及高对比度主题。上游扩展的动态自定义设置仅作用于上游主题。来源版本和许可随源码保留在 `assets/material-icon-theme/`。

## 新版预览

### 1.12.0 · 常用目录

![Normal 深浅色文件树，展示组件、状态、路由、模块和服务目录](previewIcon/forge-folders-1.12.0.png)

Normal 为 296 个目录名称提供 42 种图形，每种都有深浅色和展开、收起版本。目录展开时，右下角的图形位置保持不变。

- `src`、`app`、`components`、`pages`、`hooks`、`composables` 和 `layouts` 用于快速定位源码和界面。
- `stores` 使用状态环，`repositories` 使用分层圆柱，`routes` 使用分支，`services` 使用闪电。
- `node_modules`、`.github`、`.vscode`、`.venv`、`__pycache__`、`docs` 和 `tests` 也有独立图形。

目录按名称精确匹配，完整规则见 [normal_folders.py](scripts/normal_folders.py)。Blue Folders 与 Yellow Folders 继续沿用原有业务目录规则。

### 1.11.0 · 配置文件与扁平 Python 图标

![深浅色背景下的 JSON、YAML、TOML、环境变量和 Python 配置图标](previewIcon/forge-config-1.11.0.png)

### 1.10.0 · TS 全栈文件树

![Nest、React、Vue、Next.js 和 Fastify 文件职责图标](previewIcon/forge-normal-1.10.0.png)

以上预览按已安装的 Normal 主题资源和文件名匹配规则渲染。

### 1.8.8 · Forge Daylight · Claude

![Forge Daylight · Claude 暖色工作台配色](previewIcon/forge-daylight-claude-1.8.8.svg)

参照 Claude 默认浅色界面：编辑区为奶油纸色 `#FAF9F5`，侧栏 `#F4F2EA`、标题栏 / 活动栏 `#EDEBE2`，正文为暖墨黑 `#1F1E1D`，强调色为陶土橙 `#C96442`（当前标签、光标、主按钮、徽标）。语法色相与 Daylight 一致，橙、绿、红三色略加深，保证在奶油底上仍有 6:1 以上对比度。可在颜色主题中与 **Forge Daylight** 切换对比。

### 1.8.8 · Forge Daylight

![Forge Daylight 浅色工作台配色](previewIcon/forge-daylight-1.8.8.svg)

编辑区保持纯白；侧栏、标签栏、标题栏与当前行使用带极淡冷调的石板灰阶，逐层降低明度区分区域，不再是生硬的纯灰块。悬浮卡片与输入框为白底细边加柔和阴影，主按钮与徽标改用强调蓝。关键字红、函数紫、字符串绿、类型和布尔值蓝，Python 普通变量使用近黑。此图为配色示意，实际类型和函数识别由语言服务与语法规则共同决定。

### 1.8.0 · Agent 与后端图标

![TS / JS 圆角、AI Agent、Python 后端和 Compose 文件图标](previewIcon/agent-backend-1.8.png)

[查看 SVG](previewIcon/agent-backend-1.8.svg)。TS / JS 只调整色块外轮廓的圆角，字形、配色和尺寸沿用原版。`app` 使用应用窗口，`src` 使用代码符号；service、router、repos 分别使用实心机架、分流箭头和数据库。Python model / schema 改用实心图形，`compose.yaml` 等使用 Docker 鲸鱼标志。

新增 AI Agent 图标：`AGENTS.md`、`CLAUDE.md`、`.agents`、`.codex`、`SKILL.md`、`skills`、`*.prompt.md`、`prompts`、`mcp.json`、`mcp`、`langgraph.json` 等。造型参考 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) 的小尺寸语义图标，Agent 和后端 SVG 为本项目绘制。

### Python 后端与 One Dark Pro 改良配色

![Python 后端图标与 One Dark Pro 改良配色设计预览](previewIcon/backend-refined-1.7.1.png)

[查看 SVG](previewIcon/backend-refined-1.7.1.svg)。这是用于展示配色与图标的设计预览，不是 IDE 截图；真实高亮取决于语言服务、项目解析结果及编辑器设置。

### 语言、前端与 Python 工具链

![透明语言图标、前端框架及 Python 工具链的深浅背景预览](previewIcon/languages-1.6.png)

[查看 SVG](previewIcon/languages-1.6.svg)。大图标旁附 16px 实际尺寸示意。语言 Logo 采用透明底；TS / JS 等标志本身的色块保留，不再额外套圆角底板。

完整可搜索目录：[下载并打开 preview.html](https://raw.githubusercontent.com/weigu2700-cell/FrontEnd-icon/main/preview.html)。页面内嵌 SVG，可离线查看并切换深浅背景。

## 覆盖范围

| 分类 | 代表内容 |
| --- | --- |
| 语言与前端 | Python、Go、Java、Kotlin、Rust / Ferris、Swift、C / C++ / C#、TS / JS、Vue / index.vue、JSX / TSX、HTML、CSS、Sass、Less |
| 前端工具 | Vite、Vitest、Nuxt、Next、Svelte、Astro、Angular、Tailwind、ESLint、Prettier、npm / pnpm / Yarn / Bun、Docker、Prisma |
| 跨端 | ArkTS / ETS、HarmonyOS 工程配置、Dart、Flutter、uni-app |
| Python 工具链 | uv、Poetry、Ruff、pytest、tox、mypy、Jupyter、Hatch、PDM、pip、Cookiecutter / Copier、Conda、Django、FastAPI |
| 配置 | YAML / YML 层级键值图形；`.env` 及常见环境变体的密钥图形；pyproject、requirements、constraints、setup、.python-version |
| 后端职责 | service、repository / DAO、model / entity、schema / DTO / serializer、router / controller、dependency、auth、task / worker、migration、CRUD、config、exception、test、entry、package、utility |
| 后端目录 | repositories、routers、tasks、alembic、core / domain、CRUD、依赖注入、`.venv`、`__pycache__` 与工具缓存 |
| 制造业 ERP | 采购、销售、库存、仓库、生产、BOM、MRP、工单、工艺、质检、设备、维护、供应商、财务、物流、追溯等中英文名称 |

Blue / Yellow 共用 **318 个 SVG、1,005 条扩展名 / 父目录规则、65,477 条精确文件名规则、702 个目录别名**。大量名称由有限的职责模板组合生成，不代表人工设计了同等数量的独立图标。

文件图标保持 24 × 24 画布、等比缩放和安全留白。文件夹继续采用 Layered 结构；语言标志的长宽比保持原样，不强行拉伸成方形。

## 安装与选择主题

### 从源码生成最新安装包

需要 Python 3.9+。静态主题的构建、校验和打包不需要安装 npm 依赖。

```sh
git clone https://github.com/weigu2700-cell/FrontEnd-icon.git
cd FrontEnd-icon
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/check_proportions.py
python3 scripts/package.py
```

最后一条命令会输出 VSIX 的实际位置。安装包生成在项目目录的上一级：

```sh
code --install-extension ../forge-frontend-erp-icons-1.12.0.vsix --force
```

也可以在 VS Code 命令面板执行 **Extensions: Install from VSIX… / 扩展：从 VSIX 安装…**。若没有 `code` 命令，可先执行 **Shell Command: Install 'code' command in PATH**。

[GitHub Releases](https://github.com/weigu2700-cell/FrontEnd-icon/releases) 中的历史安装包不一定等于仓库最新版本；本次源码更新不等同于创建新 Release 或发布 Marketplace。

### 图标与代码配色分别选择

1. 执行 **Preferences: File Icon Theme / 首选项：文件图标主题**，选择 **Forge Icons · Normal**、**Forge Icons · Blue Folders** 或 **Forge Icons · Yellow Folders**。
2. 执行 **Preferences: Color Theme / 首选项：颜色主题**，选择 **Forge Daylight**、**Forge Daylight · Claude**（浅色）或 **Forge One Dark Refined**（深色）。
3. 安装更新后若菜单或资源仍未刷新，执行 **Developer: Reload Window / 开发人员：重新加载窗口**。

```json
{
  "workbench.iconTheme": "forge-icons-blue",
  "workbench.colorTheme": "Forge One Dark Refined"
}
```

图标和颜色主题互不依赖，可以只使用其中之一。恢复原有外观时，在相应主题菜单中重新选择原主题即可。

## One Dark Pro 改良配色

基于 [One Dark Pro](https://github.com/Binaryify/OneDark-Pro) 3.20.6，保留其 275 条 TextMate 语法 scope 规则与既有语言专用语义覆盖。改良集中在正文 / 注释可读性、字段红色、选择区域和提示框，而不是整体降低饱和度。

| 角色 | 颜色 |
| --- | --- |
| 编辑器背景 | `#282C34` |
| 正文 / 普通变量 | `#BFC7D5` |
| 注释，不强制斜体 | `#8D95A3` |
| 函数 / 方法 | `#61AFEF` |
| 关键字 | `#C678DD` |
| 字符串 | `#98C379` |
| 类型 / 枚举类型 | `#E5C07B` |
| 参数 / 数字 | `#D19A66` |
| 枚举成员 / 装饰器 | `#56B6C2` |
| 字段 / 属性 | `#E57C85` |

Python 语义规则兼顾 Pylance；未提供语义信息时由 TextMate 规则回退。语义前景色对背景通过 4.5:1 对比度检查，但这不等于所有 UI 状态都达到同一数值，也不保证所有显示器、环境光或个人视觉条件下的舒适度。

建议从 14px 字号、1.7 行高开始体验，字体保持自己熟悉的等宽字体。**安装插件本身不会强制修改字号或其他个人设置。**

已经使用 One Dark Pro 且暂不想重新加载窗口时，可将 [限定于该主题的设置片段](assets/one-dark-refinements.settings.json)合并进用户设置。不要直接覆盖整个 `settings.json`。该片段只对 `[One Dark Pro]` 生效；恢复时删除相应主题专用覆盖即可。

## Python 命名匹配与扩展

VS Code 原生图标主题按文件名、扩展名、语言 ID 和单级父目录匹配，**不支持 `*_service.py` 这样的通配符**。[官方规则](https://code.visualstudio.com/api/extension-guides/file-icon-theme)

项目通过常见名称组合与父目录规则覆盖，例如：

| 名称 / 路径 | 图标职责 |
| --- | --- |
| `user_service.py`、`order_service.py` | 服务 |
| `user_repository.py`、`tools_repos.py` | 数据访问 |
| `tools_model.py` | 模型 |
| `user_schema.py` | Schema / DTO |
| `user_router.py` | 路由 |
| `dependencies.py` | 依赖注入 |
| `test_user_service.py` | 测试 |
| `services/custom_name.py` | 由直接父目录识别为服务 |
| `__init__.py` | 包入口，精确文件名优先 |

自定义业务前缀未覆盖时，运行文件名索引脚本，然后重新构建并安装：

```sh
python3 scripts/sync_python_names.py /path/to/your/backend
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/package.py
```

脚本只枚举文件名，忽略虚拟环境和缓存，不读取、解析或执行 Python 源码。它不会后台监听项目；新建或重命名自定义文件后需要再次运行。索引结果保存在 `assets/python-local-names.json`，提交前请确认其中没有不希望公开的文件名。

`requirements-自定义名称.txt`、深层目录与其他新命名也可能需要显式补充。文件名匹配仅为显示用途，不表示插件理解了业务代码的真实含义。

## 开发与校验

| 文件 | 用途 |
| --- | --- |
| `scripts/build.py` | 生成 SVG、文件映射、预览目录及扩展清单 |
| `scripts/flat_icons.py` | 透明语言与工具图形 |
| `scripts/python_backend.py` | Python 职责与命名规则 |
| `scripts/generate_focus_theme.py` | 从上游 One Dark Pro 生成改良主题 |
| `scripts/validate.py` | 资源、名称匹配、语义区分及对比度校验 |
| `scripts/check_proportions.py` | 等比变换与文件夹轮廓校验 |
| `scripts/preview_backend.py` | 生成代码区与后端图标的设计预览 SVG |
| `assets/sources.json` | 图形来源与 SHA-256 |
| `assets/upstream/` | One Dark Pro 源文件、版本和校验记录 |

扩展仅贡献静态图标和颜色主题，没有 `main`、激活事件或后台扫描程序。单独运行的开发脚本具有各自的文件读写行为；例如构建会写入生成资源，文件名索引会读取指定项目的目录清单。此说明不覆盖 VS Code、语言服务及其他已安装扩展的行为。

## 免责声明

以下说明用于阐明项目定位、风险和许可边界，**不是法律意见，不是第三方授权书，也不保证在所有司法辖区均产生相同法律效果**。任何免责均以适用法律允许的范围为限；不能通过本声明排除法律不允许排除的义务或责任。

### 1. 项目身份与非关联

Forge Icons 是独立第三方社区项目。除另有明确、可核实的书面声明外，与 Microsoft、Python Software Foundation、Google、Oracle、JetBrains、Kotlin Foundation、Rust Foundation、Huawei、各前端框架、工具及品牌权利人不存在官方隶属、赞助、合作、认证或认可关系。技术名称、Logo 和相关视觉元素仅用于描述文件类型、兼容场景或记录参考来源，不代表官方产品或官方推荐。

### 2. 版权、商标与素材授权

代码许可、字体许可、图形版权和商标使用政策是不同的权利体系。项目不主张取得第三方名称、Logo、字体或品牌资产的所有权；项目自身许可证也不授予任何第三方商标、专利、品牌或其他知识产权的使用权。

**公开可访问、提供下载、注明来源、个人使用、非营利、重新绘制、改变配色、缩放或适配图标尺寸，均不当然等于已经获得复制、修改、商用或再分发授权。免责声明不能补足缺失的授权。** 已记录来源或已附开源许可证，也不应被理解为维护者已对所有素材、所有国家或所有使用场景完成权利审查。

部分既有品牌适配素材仍有待核实的使用条件，详见 [ICON-LICENSE-AUDIT.md](ICON-LICENSE-AUDIT.md)。仓库公开不构成对这些待确认事项的消除或对所有素材合法性的保证。计划商用、嵌入其他产品、重新打包、发布插件市场、制作宣传品或再分发时，应逐项确认适用条件，必要时取得权利人授权或替换素材。

### 3. 按现状提供，不作担保

在适用法律允许的最大范围内，项目按现状与现有可用性提供，不作任何明示、默示或法定担保，包括但不限于适销性、特定用途适用性、权属、不侵权、准确性、完整性、兼容性、安全性、可靠性、持续可用性、无错误或不中断。维护者不保证始终适配新版本 IDE、语言服务、框架、操作系统或显示环境，也不承诺固定更新、响应或支持时限。

### 4. 使用、配置与业务判断风险

使用者应自行判断是否适合其设备、项目和用途，在安装、合并设置、运行开发脚本、更新或回退前保存必要备份。文件和目录图标依据名称规则匹配，可能存在误匹配、漏匹配、优先级差异或过时配置；图标、颜色和预览均不能替代源码审查、真实文件类型验证、安全检查或业务判断。预览只是示意，实际显示可能受缩放、字体、语言服务和其他设置影响。

### 5. 显示舒适度与无障碍边界

配色、字号、亮度、对比度与长时间使用感受具有个体及环境差异。项目不是医疗产品，不提供改善视力、预防疲劳或其他健康结果的承诺；数值对比度检查也不等于整套界面已获得无障碍认证。使用者应根据个人需要调整外观，并可随时恢复原主题。

### 6. 责任限制

在适用法律允许的最大范围内，作者、维护者及贡献者不对因使用、无法使用、安装、更新、配置、修改、分发或依赖本项目而产生的索赔、直接或间接损失、附带、特殊、后果性或惩罚性损害承担责任，包括但不限于数据或配置丢失、业务中断、利润或机会损失、替代成本、兼容性问题及第三方权利争议，无论基于合同、侵权或其他责任理论，亦无论是否已获知此类损害的可能性。**本条不排除适用法律不允许排除或限制的责任**；具体边界以适用法律和有效许可条款为准。

### 7. 外部链接与第三方变化

外部网站、下载入口、政策、许可证和商标规则由相应第三方控制，可能变化、失效或存在不同版本。提供链接不代表对其内容、持续可用性或全部使用条件作出保证。项目说明不覆盖用户设备中的其他扩展、语言服务、网站或软件。

### 8. 许可优先与权利反馈

本声明不改变项目和第三方资源原有的许可证，不撤回已有许可证有效授予的权利，也不替代许可证要求的署名、版权、NOTICE 或其他义务。若本声明与具有约束力的适用许可证或强制性法律规则不一致，依相应有效条款和法律规则处理，而不是理解为本声明可凌驾于其上。

如果您认为某项素材涉及您的合法权益，请通过 [GitHub Issues](https://github.com/weigu2700-cell/FrontEnd-icon/issues)提供具体文件路径、权利依据及问题说明。请不要在公开 Issue 中披露密钥或其他敏感信息。维护者将在核实后根据实际情况更正说明、补充许可、替换或移除相关内容；受理反馈本身不构成对争议事实或法律责任的预先承认。

## 许可证与来源

| 内容 | 说明 |
| --- | --- |
| 本项目原创代码与原创资源 | [LICENSE](LICENSE)，仅覆盖项目有权许可的相应内容 |
| MDI 语义图形 | [Apache-2.0](LICENSE-APACHE-2.0.txt) 与 [第三方声明](THIRD-PARTY-NOTICES.txt) |
| Devicon 品牌 SVG 导出 | [MIT 许可及版权声明](LICENSE-devicon.txt)，不替代品牌商标条件 |
| Barlow Bold 字体 | [SIL OFL 1.1](LICENSE-OFL-Barlow.txt) |
| One Dark Pro 配色基线 | [Binaryify 的 MIT 许可](LICENSE-OneDark-Pro.txt) |
| Python、Kotlin、Ferris 及其他品牌素材 | [素材检查记录](ICON-LICENSE-AUDIT.md)、[第三方声明](THIRD-PARTY-NOTICES.txt)、[来源校验表](assets/sources.json)；分别适用其条件 |

项目包含混合来源内容，不能把整个仓库中的全部素材一概视为本项目原创或仅受 MIT 约束。

## 更新记录

- **1.12.0** Normal 新增 42 种常用目录图形，覆盖 296 个目录名，支持深浅色与展开、收起状态。
- **1.11.1** 三套图标主题统一使用 [Docker 新版鲸鱼标志](https://www.docker.com/company/newsroom/media-resources/)。Dockerfile、Compose 和 `.dockerignore` 随深浅背景切换浅色和黑色图标。
- **1.11.0**：Normal 重绘 JSON、YAML、TOML、dotenv、XML、INI、Schema、包清单、锁文件、TS / JS 配置和 Python 项目与依赖图标。修复普通 JSON 误用 HarmonyOS 图标的问题。三种文件图标主题共用蓝黄纯色 Python 双蛇。

- **1.10.0**：重绘 Normal 的 17 个 TS 全栈职责图标，区分 Nest 模块、控制器和服务，补充 Next 页面与布局、React Hooks、Vue 组合函数及 Fastify 插件的目录匹配。

- **1.9.2**：Normal 按 React、Vue、Nest、Next 和 Fastify 的项目习惯匹配。以 Nest 为默认解释，`*.module.ts` 显示 Nest 标志，`*.controller.ts` 显示请求入口，`*.plugin.ts` 显示连接图形。支持 `vitest.config.e2e.ts`。

- **1.9.1**：Normal 的 store 使用双状态开关，service 使用齿轮，route 使用分岔箭头，repository 使用数据库图形。

- **1.9.0**：Normal 增加 TS 全栈职责、页面入口、数据层和分环境测试配置的匹配。

- **1.8.12**：恢复 Normal 中原本 Forge 的语言与框架图标，继续使用 Material 配置图标和统一蓝色目录。

- **1.8.11**：Normal 改用 Material Icon Theme 文件与配置图标规则，所有目录继续使用默认蓝色文件夹。

- **1.8.10**：Normal 的所有目录统一使用默认蓝色文件夹，展开状态使用对应的蓝色展开图标。

- **1.8.9**：新增 Normal 图标主题，保留语言和框架 Logo，其余采用 VS Code Minimal 原生文件与目录图标。

- **1.8.8**：Daylight 界面底色改为冷调石板灰阶（侧栏 `#F6F7F9`、标题栏 / 活动栏 `#EEF0F4`、当前行 `#F4F6FA`、边线 `#E2E5EB`），主按钮与徽标改用强调蓝，补齐分区标题、面包屑、阴影等表面字段；语法字色与图标未改动。新增 **Forge Daylight · Claude** 暖色浅色主题。
- **1.8.7**：Daylight 改为纯白编辑区和中性灰界面，提高语法色的色相区分，修正 Python 调用参数继承函数色的问题。

- **1.8.6**：Daylight 的未使用代码保留全不透明字色，改用细线标记；Python 普通变量用墨黑、类型用深蓝。
- **1.8.5**：加深 Daylight 的所有主要字色和注释，强化选中与差异高亮上的可读性。
- **1.8.4**：按参考图重配 Daylight 的语法角色色与近白编辑背景，完善 JS / TS 作用域映射。
- **1.8.3**：加深 Daylight 正文、注释与语法色，增加低饱和的差异行和词级高亮。
- **1.8.2**：Daylight 改为暖纸白与中性灰，降低冷蓝面积，保持语法角色区分。
- **1.8.1**：增加 Forge Daylight 浅色配色；重绘 Agent 图标并提供深浅色适配。
- **1.8.0**：TS / JS 色块圆角；新增 AI Agent 图标；重绘 app、src 和 Python 后端职责图形；Compose 配置改用 Docker 图标。
- **1.7.1**：以 One Dark Pro 为基础改良正文、注释、字段、选中状态与提示框，保留上游语言规则；补齐来源和许可。
- **1.7.0**：增加 Python 后端职责与目录规则，重构 YAML / dotenv 图标。
- **1.6.0**：透明语言与前端图形；补齐 Python 工具链及深浅背景适配。
- **1.5.0**：语言素材和 Barlow 字形来源记录。
- **1.4.3 及更早版本**：ArkTS / HarmonyOS、前端与 ERP 文件夹图标及双配色目录。

## 反馈与致谢

[提交问题或建议](https://github.com/weigu2700-cell/FrontEnd-icon/issues)。感谢 Visual Studio Code、One Dark Pro / Binaryify、Material Design Icons、Devicon、Barlow 及相关语言与框架社区提供的开放工具、文档和素材。

致谢与文件类型支持不代表上述项目或组织为 Forge Icons 背书。
