# 1.7.1 配色来源

Forge One Dark Refined 基于 One Dark Pro 3.20.6 的 MIT 主题文件改良。完整保留 Binaryify 版权声明及 MIT 许可，见 LICENSE-OneDark-Pro.txt。assets/upstream/ 保留源文件和 SHA-256。本版本的配色来源不同于下方 1.7.0 的原创 Focus 历史记录。

---

# 1.7.0 补充

2026-11-02：新增 YAML / dotenv 原创实体图形；Python 职责和目录图形复用已附 Apache-2.0 许可的 MDI 路径。Forge Focus Dark 为本项目原创配色，不复制 One Dark Pro 主题文件。本机使用，未发布线上 Release。

---

# 1.6.0 本机语言图标更新

日期：2026-11-02。按用户要求用于个人本机；本次未发布插件市场或线上 Release。

- Python、Go、Vue、Kotlin、uv、Ruff、Svelte、Sass 等采用官方素材作为文件标识；去掉插件额外的底板，保持路径等比。
- React、TypeScript、JavaScript、Dart、Flutter、C / C++ / C#、Swift、前端工具等使用 Devicon 提供的品牌 SVG 导出，随包保留其 MIT 许可。版权许可不转移各品牌商标权；这些品牌并未为插件背书。
- Java 为本项目针对 16px 绘制的简化实体咖啡杯：红色蒸汽、蓝色杯身，参考语言的咖啡意象。不是 Oracle 原始 Logo 文件。下载的 Devicon Java 素材只作为参考保存在 assets。
- Python master 中单独的投影椭圆已移除，保留蓝黄双蛇路径与渐变。TS / JS / Swift 等标志自身的色块保留，并未再加一层圆角背景。
- 新增 Python 项目、依赖、构建、版本、pip、tox、mypy、Jupyter、Django、FastAPI、PDM、Hatch、Cookiecutter / Copier、Conda 的简化填充标识。未把手绘简化标识标称为品牌官方素材。
- 浅色主题的 Ruff 使用深橄榄色；Astro、Nuxt、pnpm 提供对比度变体，几何保持一致。

素材 URL 和 SHA-256 见 assets/sources.json；Devicon 许可见 LICENSE-devicon.txt。以下为历史版本记录，不代表 1.6.0 仍未采用相应图形。

---

# 1.5.0 历史检查记录

核对日期：2026-10-08。适用版本：VS Code Forge Icons 1.5.0。

检查的是版权许可和品牌使用政策；开源代码许可不自动授权商标。本记录不是法律意见，也不保证所有地区、分发方式和后续用途均无风险。

## 本次采用的素材

| 文件标识 | 来源与权利人 | 使用依据 | 本次处理 |
| --- | --- | --- | --- |
| Python® `.py` / `.pyi` | [PSF 官网素材](https://www.python.org/community/logos/)；Python Software Foundation | [PSF 商标政策](https://www.python.org/psf/trademarks/)允许未改动标志用于标识 Python 语言及兼容文件 | 1.11.0 采用自绘扁平蓝黄双蛇，原始 SVG 保留在素材目录。该版本使用了改绘图形，原样使用条款不能作为改绘授权依据 |
| Kotlin® `.kt` / `.kts` | [JetBrains 官方素材包](https://resources.jetbrains.com/storage/products/kotlin/docs/kotlin-logos.zip) | [Kotlin Foundation 指南](https://kotlinfoundation.org/guidelines/)的 III 节允许在语言图标组及源码文件中使用 icon | 使用独立 Kotlin icon，保留形状、颜色和比例；仅作为源码文件类型标识。不得移用为 Forge 插件自身图标、商标或商品标识 |
| Rust `.rs` | [Ferris 作者网站](https://rustacean.net/)；Karen Rustad Tölva | 作者公开放弃 Ferris 版权及相关权利（公有领域献用） | 使用 Flat Ferris SVG，保留形状和颜色，按实际墨迹边界等比缩放。Ferris 是社区吉祥物，不是官方 Rust 齿轮商标 |
| TS / JS / Go / Java / Swift / C 等字母标签 | [Barlow](https://github.com/google/fonts/tree/main/ofl/barlow)；Copyright 2017 The Barlow Project Authors | SIL Open Font License 1.1，完整文件见 LICENSE-OFL-Barlow.txt | 从 Barlow Bold 生成填充轮廓；不依赖系统字体，不把字母标签宣传为官方语言 Logo；替换旧 Helvetica 字形导出数据 |

Python and the Python logos are trademarks or registered trademarks of the Python Software Foundation. They are used here to identify Python source files under the PSF Trademark Usage Policy; this project is not affiliated with or endorsed by the PSF.
Kotlin is a registered trademark of the Kotlin Foundation / its respective owners. This project is not associated with JetBrains, Google, or the Kotlin Foundation.
Ferris the Rustacean by Karen Rustad Tölva: https://rustacean.net/ . Unofficial Rust mascot; no endorsement is implied.
Copyright 2017 The Barlow Project Authors (https://github.com/jpt/barlow). Font software: SIL OFL 1.1.

原始 SVG、字体下载保存在 assets/；SHA-256 与下载地址见 assets/sources.json。运行时图标删除编辑器元数据，仅保留被允许的静态矢量元素。字母导出命令：

```sh
swift scripts/export-lettering.swift scripts/lettering.json assets/fonts/Barlow-Bold.ttf scripts/glyph-bounds.json
python3 scripts/build.py
```

## 本次未引入的官方商标

- Go：当前 [Go 品牌指南](https://go.dev/brand)将商标和 BSD 版权许可分别管理，对 stylized Go Logo 的指示性使用、与徽标组合等设有限制。本次继续使用普通 GO 字母标签，不引入官方速度线 Logo。
- Rust：未引入官方齿轮 / R 商标；其[商标政策](https://rustfoundation.org/policy/rust-trademark-policy/)与 Logo 的版权许可需要同时遵守，不能仅凭 CC BY 判断使用范围。
- Java、Swift、C / C++ / C#：本次未下载或复制其官方品牌图形，继续采用开源字体字母标签。

## 既有素材的待确认项

本次不是整套图标的完整法律清理。既有 ArkTS / HarmonyOS 图形虽然记录了华为官网来源，但目前没有找到支持这些改编图形公开再分发的明确许可；仅注明来源、重新描绘或声明非官方不能替代授权。公开上架前应取得适用授权，或替换为不模仿品牌图形的通用文件标识。

既有 React、Dart、Flutter、Nuxt、Vue 等框架图形也需分别核对完整版权与商标条款；本次未以语言新素材的许可推定覆盖它们。MDI 业务图形继续随包附带已有 Apache-2.0 许可和来源说明。

本版本在本机更新使用；未发布 Marketplace、GitHub Release，也未发送授权申请。若计划公开上架，应先处理上述待确认项。
