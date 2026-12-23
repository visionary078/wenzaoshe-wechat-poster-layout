# wenzaoshe-wechat-poster-layout

问造社Lab 专属「网格纸 + 蓝橙卡片 + Ask-8D 雷达图 + 深色宣言条」海报风公众号排版 Agent Skill，已内置问造社官方横版 Logo、文末二维码尾图、Ask-8D 矢量雷达图与一键打包/防断标题切图脚本。

## 目录结构

```text
wenzaoshe-wechat-poster-layout/
├── SKILL.md                              # Agent Skill 主指令文件（遵循标准 Agent Skills 规范）
├── README.md                             # 项目说明与使用指南
├── assets/
│   ├── brand-header-logo.png             # 问造社官方横版 Logo（1800x700 RGBA 透明底）
│   ├── brand-tail-qrcode.png             # 问造社Lab 文末品牌尾图（含官方 Logo、口号与公众号二维码）
│   └── ask-8d-radar.svg                  # Ask-8D 八维素养观察框架矢量雷达图
├── references/
│   ├── brand-profile.md                  # 问造社Lab 品牌定调、色彩语义、口号与排版规范
│   └── template-components.html          # 全内联公众号兼容组件库 + 预览工具栏 + 一键复制/PDF脚本
└── scripts/
    ├── embed_assets.py                   # 自动将官方 Logo 与尾图以 base64 内嵌至最终单文件 HTML
    └── slice_poster.py                   # 智能识别空白网格缝隙与章节线的长海报切割脚本
```

## 快速安装与使用

### 1. 在 Claude Code / Cursor / Codex / OpenClaw 等工具中使用

将本仓库克隆或复制到对应平台的 `skills/` 目录中：

```bash
# Claude Code 示例
git clone <你的 GitHub 仓库地址> ~/.claude/skills/wenzaoshe-wechat-poster-layout
```

触发示例：

> 用 `wenzaoshe-wechat-poster-layout` 帮我把下面这篇活动复盘文案排成问造社海报风公众号 HTML，并切 4 张长图：[粘贴文案]

### 2. 辅助脚本用法

**将官方 Logo 和二维码尾图内嵌为单文件 HTML：**

```bash
python scripts/embed_assets.py article.html -o article_standalone.html
```

**将长海报渲染图无断标题切割为 4 条 PNG：**

```bash
python scripts/slice_poster.py full_poster.png --strips 4 --out-dir ./slices
```

## 推送到 GitHub 步骤

解压本压缩包后，在 `wenzaoshe-wechat-poster-layout` 文件夹内执行：

```bash
git init
git add .
git commit -m "feat: add wenzaoshe-wechat-poster-layout skill with brand assets"
git branch -M main
git remote add origin https://github.com/<你的用户名>/wenzaoshe-wechat-poster-layout.git
git push -u origin main
```
