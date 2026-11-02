# Forge Icons · Frontend, Python & ERP

为 VS Code 提供透明语言图标、Python 后端职责图标、Layered 业务目录，以及基于 One Dark Pro 改良的代码配色。

[![Version](https://img.shields.io/badge/version-1.7.1-blue.svg)](package.json)
[![VS Code](https://img.shields.io/badge/VS%20Code-%5E1.80.0-007ACC.svg)](https://code.visualstudio.com/)
[![Icons](https://img.shields.io/badge/icons-295%20SVG-orange.svg)](icons)
[![License](https://img.shields.io/badge/license-see%20notices-lightgrey.svg)](THIRD-PARTY-NOTICES.txt)

> **独立第三方项目，非任何技术品牌的官方产品。** 原创代码、第三方图形、商标、字体与衍生配色分别适用各自条件。下载、个人使用或免责声明本身均不构成第三方授权；使用和再分发前请阅读[完整免责声明](#免责声明)、[第三方声明](THIRD-PARTY-NOTICES.txt)与[素材检查记录](ICON-LICENSE-AUDIT.md)。

## 新版预览

### Python 后端与 One Dark Pro 改良配色

![Python 后端图标与 One Dark Pro 改良配色设计预览](previewIcon/backend-refined-1.7.1.png)

[查看 SVG](previewIcon/backend-refined-1.7.1.svg)。这是用于展示配色与图标的设计预览，不是 IDE 截图；真实高亮取决于语言服务、项目解析结果及编辑器设置。

### 语言、前端与 Python 工具链

![透明语言图标、前端框架及 Python 工具链的深浅背景预览](previewIcon/languages-1.6.png)

[查看 SVG](previewIcon/languages-1.6.svg)。大图标旁附 16px 实际尺寸示意。语言 Logo 采用透明底；TS / JS 等标志本身的色块保留，不再额外套圆角底板。

### 文件夹与制造业业务图标

![前端、跨端及制造业 ERP 的 Layered 文件夹图标预览](previewIcon/forge-icons-preview.png)

上图保留早期目录设计示例，部分语言图标以本页新版预览为准。所有目录保留文件夹页签及外轮廓，普通目录有蓝色、黄色两套主题。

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

当前生成：**295 个 SVG、994 条扩展名 / 父目录规则、65,446 条精确文件名规则、679 个目录别名**。大量名称由有限的职责模板组合生成，不代表人工设计了同等数量的独立图标。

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
code --install-extension ../forge-frontend-erp-icons-1.7.1.vsix --force
```

也可以在 VS Code 命令面板执行 **Extensions: Install from VSIX… / 扩展：从 VSIX 安装…**。若没有 `code` 命令，可先执行 **Shell Command: Install 'code' command in PATH**。

[GitHub Releases](https://github.com/weigu2700-cell/FrontEnd-icon/releases) 中的历史安装包不一定等于仓库最新版本；本次源码更新不等同于创建新 Release 或发布 Marketplace。

### 图标与代码配色分别选择

1. 执行 **Preferences: File Icon Theme / 首选项：文件图标主题**，选择 **Forge Icons · Blue Folders** 或 **Forge Icons · Yellow Folders**。
2. 执行 **Preferences: Color Theme / 首选项：颜色主题**，选择 **Forge One Dark Refined**。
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

- **1.7.1**：以 One Dark Pro 为基础改良正文、注释、字段、选中状态与提示框，保留上游语言规则；补齐来源和许可。
- **1.7.0**：增加 Python 后端职责与目录规则，重构 YAML / dotenv 图标。
- **1.6.0**：透明语言与前端图形；补齐 Python 工具链及深浅背景适配。
- **1.5.0**：语言素材和 Barlow 字形来源记录。
- **1.4.3 及更早版本**：ArkTS / HarmonyOS、前端与 ERP 文件夹图标及双配色目录。

## 反馈与致谢

[提交问题或建议](https://github.com/weigu2700-cell/FrontEnd-icon/issues)。感谢 Visual Studio Code、One Dark Pro / Binaryify、Material Design Icons、Devicon、Barlow 及相关语言与框架社区提供的开放工具、文档和素材。

致谢与文件类型支持不代表上述项目或组织为 Forge Icons 背书。
