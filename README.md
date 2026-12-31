# 物理复习提纲阅读器

[![Online Demo](https://img.shields.io/badge/Online%20Demo-Open-0f6b5c?style=flat-square)](https://thunderauthur-source.github.io/physics-review-reader/)
[![Release](https://img.shields.io/github/v/release/thunderauthur-source/physics-review-reader?style=flat-square)](https://github.com/thunderauthur-source/physics-review-reader/releases/tag/v1.0)
[![GitHub Stars](https://img.shields.io/github/stars/thunderauthur-source/physics-review-reader?style=social)](https://github.com/thunderauthur-source/physics-review-reader)

> 把「复习提纲」「教材」「课堂讲义」「习题解答」放在同一个窗口里的离线 / 网页阅读器。
> 左侧点提纲卡片，右侧直接跳到对应页；支持教材与讲义双链接、反向定位、搜索、书签、笔记和框选高亮。

[**在线使用**](https://thunderauthur-source.github.io/physics-review-reader/) · [**下载 Windows 安装版**](https://github.com/thunderauthur-source/physics-review-reader/releases/tag/v1.0) · [**问题反馈**](https://github.com/thunderauthur-source/physics-review-reader/issues)

> 如果这个项目帮你省了时间，欢迎在仓库右上角点一个 ⭐ Star，或把网页版链接发给需要的同学。

<p align="center">
  <img src="docs/screenshots/qm.png" width="49%" alt="量子力学界面">
  <img src="docs/screenshots/thermo.png" width="49%" alt="热力学统计物理界面">
</p>
<p align="center">
  <img src="docs/screenshots/anime-theme.png" width="82%" alt="二次元主题与溟月表情包">
</p>

## 目录

- [项目简介](#项目简介)
- [功能](#功能)
- [数据规模](#数据规模)
- [快速开始](#快速开始)
- [使用指南](#使用指南)
- [快捷键](#快捷键)
- [技术实现](#技术实现)
- [目录结构](#目录结构)
- [构建与维护](#构建与维护)
- [部署](#部署)
- [已知限制](#已知限制)
- [常见问题](#常见问题)
- [版本](#版本)
- [版权声明](#版权声明)

## 项目简介

这是一个为期末复习做的双课程阅读器，把两门课的提纲和原始资料绑定在一起：

- **量子力学**：格里菲斯《量子力学概论》教材、习题解答、36 份课堂课件
- **热力学统计物理**：汪志诚《热力学·统计物理》第六版教材、3 份课堂讲义

提纲里的每个知识点不再只是文字，而是带页码定位的卡片：

```
§2.2 麦克斯韦关系的简单应用
教材 pp.43–45 · 讲义 pp.14–20
```

点「教材」跳教材，点「讲义」跳课堂讲义；从教材/讲义的任意一页也能点「定位卡片」回到提纲。

项目同时提供三种形态：

| 形态 | 入口 | 适合 |
|---|---|---|
| 在线网页版 | [thunderauthur-source.github.io/physics-review-reader](https://thunderauthur-source.github.io/physics-review-reader/) | 发给同学，输入网址直接用 |
| Windows 安装版 | [Releases](https://github.com/thunderauthur-source/physics-review-reader/releases/tag/v1.0) | 本机离线使用，Edge 应用窗口 |
| 离线单文件 | `HTML/量子力学复习提纲_第1-3章.html`、`HTML/热力学统计物理_复习提纲_第1-3章.html` | 断网双击，KaTeX 已内联 |
| 源码 / 静态站 | 本仓库 | 自己改提纲、换资料、部署到别的平台 |

## 功能

- **双课程切换**：量子力学 / 热力学统计物理，界面主题跟着切换（粉紫 / 青绿）
- **教材 + 讲义双链接**：热统 58 张卡片全部带教材页码，55 张同时带讲义页码
- **反向定位**：翻到教材/讲义某页，自动匹配提纲卡片；点「定位卡片」滚到对应位置并高亮
- **量子力学细粒度链接**：卡片、式号、图号、习题号都能跳页；111 道习题有解答页映射
- **全局搜索**：跨两门课搜标题、概念、公式，结果直接跳文档 + 页码 + 卡片
- **章节目录**：按文档分组，教材 36 节 + 三份讲义各节，共 69 条
- **书签 / 笔记 / 高亮**：按「课程 + 文档 + 页码」保存；高亮是图片上的框选，缩放后位置不跑
- **阅读体验**：页码滑杆、滚轮到底/到顶翻页、左右箭头点击翻页、页码提示、适宽/缩放、专注模式、提纲全屏、移动端底部切换、分栏宽度记忆、上次课程记忆
- **学习数据**：导出当前页 PNG、备份/恢复 JSON（进度、书签、笔记、高亮、布局）
- **完整推导**：81 张卡片全部补齐 8–40 步教材级推导，共 1383 步；每步标注依据/检查；浅色/深色主题均使用高对比度底色与文字
- **三套独立遮罩**：结论 / 公式 / 推导分别开关，支持单块 👁、点击恢复、计数和刷新记忆
- **知识点弹卡**：151 个不同知识点可点击，弹卡内可跳提纲卡片或教材/讲义页
- **作业与题解板块**：12 份作业/小测/指南独立成板，左侧目录切换，原页面公式与排版保持原样；顶栏「作业」可直接进入
- **二次元主题**：溟月表情包（22 张静态 + 66 张动图）、章首大图、卡片右上角/结尾随读表情；支持悬停动效和点击放大
- **完全离线**：不联网、不占端口、没有后端；在线版和单文件 HTML 都只是静态文件

## 数据规模

| 课程 | 文档 | 页数 | 提纲卡片 |
|---|---|---|---|
| 量子力学 | 教材 1 + 习题解答 1 + 课件 36 | 1133 | 39 |
| 热力学统计物理 | 教材 1 + 讲义 6 | 765 | 58 |
| **合计** | **45** | **1898** | **97** |

页面图统一为 WebP：宽 1050–1400 px，合计约 155 MB；在线版按需加载，打开一页只取当前页和前后各一页。

页码偏移（PDF 页 → 印刷页）：

| 文档 | 偏移 | 换算 |
|---|---|---|
| 量子力学教材 | 12 | 印刷页 = PDF 页 − 12 |
| 量子力学题解 | 6 | 印刷页 = PDF 页 − 6 |
| 热统教材 | 15 | 印刷页 = PDF 页 − 15 |
| 所有课件 / 讲义 | 0 | PDF 页即页码 |

## 完整推导与自测

2026-10 内容增强后，旧 81 张卡片带教材级完整推导；2026-11 新增 §4.4 与第 5 章 6 张卡片；2026-12 新增第 7 章 7.4/7.5、第 8 章含时微扰与辐射、第 9 章散射共 8 张卡片。旧卡片统计如下：

| 课程 | 卡片 | 推导步数 | KaTeX 公式元素 |
|---|---:|---:|---:|
| 量子力学（旧 23 张） | 23 | 480 | 2678 |
| 量子力学（2026-11 新增） | 6 | 52 段脉络 | — |
| 量子力学（2026-12 第7–9章） | 10 | 新增章节 8 张 | — |
| 热力学统计物理 | 58 | 903 | 1882 |
| **合计** | **97** | **新增章节另计** | **4560+** |

- 量子力学 §1.1 是 25 步样卡，§4.1–§4.3 各 25 步，其余 19 张各 20 步；2026-11 新增 §4.4 两张、§5.1 两张、§5.2/§5.3 各一张，每张 8–10 步推导脉络；2026-12 新增 §7.1/§7.2/§7.4/§7.5、§8.1–§8.3、§9.2–§9.4 共 10 张，每张 2–5 步推导脉络；热统原有 36 张各 20 步，新增 22 张 8–10 步
- 每一步包含「依据」或「检查」，写明条件、符号约定、适用边界
- 三套独立遮罩：结论 81 块、公式 170 块、推导 1383 步；顶栏实时计数，支持单块 👁、点击恢复、localStorage 记忆
- 151 个不同知识点可点击弹卡，卡内可跳提纲卡片或教材/讲义页
- 离线单文件已内联 KaTeX 的 CSS、JS 和字体，断网双击即可打开；单文件里的教材/讲义页链接不会打开 PDF

## 拓展内容（2026-11）

- **作业与题解 · 独立板块**：量子力学 6 份 + 热统 6 份，统一目录与切换，保留每份原页面的公式排版
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/homework_solutions.html>
  - 量子力学：动量空间四题、不确定原理小测、有心力场作业、自旋小测、微扰作业、氢原子精细结构
  - 热力学统计物理：第三章相变、第四章多元系、第六章近独立粒子、第七章玻尔兹曼统计、第八章玻色/费米统计、统计 6–8 章学习指南
- **动量空间四题题解**：坐标期望值、运动高斯波包、自由粒子动量空间方程、谐振子经典禁区概率
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/homework_momentum.html>
- **氢原子电子云 · 五种轨道**：1s、2s、2p<sub>z</sub>、3d<sub>z²</sub>、3d<sub>xy</sub> 的 |ψ|² 截面图、量子数与节点
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/hydrogen_clouds.html>
- **代码版**：左图右代码，附核心 Python 与复制按钮
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/hydrogen_clouds_code.html>
- **汇报材料**：`发布/氢原子电子云.pdf`（5 页左图右码版）、`发布/氢原子电子云.pptx`（10 页公式版，约 4 分 40 秒，含演讲备注）
- **热力学第六章习题详解**：教材 pp.155–156 的 6.1–6.6 题，含原题、逐步推导与结果汇总
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/thermo_ch6_solutions.html>
- **热力学第七章习题详解**：教材 pp.182–185 的 7.1、7.2、7.5、7.8、7.9、7.16、7.17、7.19、7.21、7.22、7.24，含公式来源、逐步推导、关键曲线与结果汇总
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/thermo_ch7_solutions.html>
- **统计物理第八章 10 题详解**：弱简并气体、二维无 BEC、谐振势 BEC、光子数、太阳温度、银电子气、声速、二维电子气、磁光陷阱与核物质
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/thermo_ch8_solutions.html>
- **统计物理 6–8 章学习指南**：从数状态、配分函数到巨配分函数，按“物理图像 → 推导 → 检查点”组织，适合补统计部分
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/thermo_statistics_guide.html>
- **量子力学第1–3章 90分钟复习讲义**：两节课教学流程、关键结论、做题模板、课堂例题与自测，适合快速串讲
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_ch1_3_review_handout.html>
- **量子力学第2–3章 详细推导附册**：逐节补全第2章势场与第3章形式理论的推导，供学生课后自学
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_ch2_3_derivations.html>
- **量子力学第4–5章 90分钟复习讲义**：三维空间、氢原子、角动量、自旋、全同粒子、固体与量子统计教学流程、模板与练习
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_ch4_5_review_handout.html>
- **量子力学第4–5章 详细推导附册**：逐节补全球坐标、氢原子、角动量、自旋、全同粒子、原子、固体与量子统计
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_ch4_5_derivations.html>
- **量子力学 2024A / 2025 真题原题对照**：两套 A 卷原题 + 可折叠答案与详解、考点分析、易错点与复习建议
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_exams_2024A_2025_solutions.html>
- **量子力学 含时微扰与辐射 5 题**：二能级一阶振幅、均匀势场整体相位、氢原子 Stark 矩阵元、半衰期、自发辐射与热激发射
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_time_dependent_quiz_solutions.html>
- **量子力学 第九章散射 5 题**：硬球相移、Rutherford 冲量近似、球形 δ 壳 Born 近似、Yukawa 积分、光学定理
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_scattering_quiz_solutions.html>
- **量子力学氢原子精细结构 3 题详解**：有效磁场估算、玻尔能量的精细结构常数形式、L·S 的六个对易式
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_hydrogen_fine_solutions.html>
- **量子力学微扰作业 4 题详解**：三维方势阱 δ 微扰、简并态正交性、突然加砖的含时跃迁、谐振子弹簧常数变化
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_perturbation_hw_solutions.html>
- **量子力学自旋小测 8 题详解**：夸克自旋、旋量归一化、对易关系、自旋期望值、磁共振、经典电子模型与含时演化
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/qm_spin_quiz_solutions.html>
- **统计物理 PPT—教材—指南对照**：第六、七章 PPT 逐页对照教材页码与指南小节；第八章按教材节次补充
  <https://thunderauthur-source.github.io/physics-review-reader/app/renderer/thermo_ppt_map.html>
- 生成脚本：`构建/生成氢原子电子云.py`、`构建/生成氢原子汇报PPT.py`、`构建/添加氢原子公式页.py`、`构建/添加表情包.py`

三处副本（`程序/resources/app/renderer`、`docs/app/renderer`、`发布/网页版/app/renderer`）内容保持一致；作业板块入口在阅读器顶栏「作业」、量子力学提纲顶部/侧栏，以及热统提纲顶部/侧栏。

## 快速开始

### 在线网页版

直接打开：

```
https://thunderauthur-source.github.io/physics-review-reader/
```

不需要注册、不需要下载。进度和书签存在**当前浏览器**的 localStorage 里。

### Windows 安装版

从 [Releases](https://github.com/thunderauthur-source/physics-review-reader/releases/tag/v1.0) 下载：

```
PhysicsReader_v1.0_Installer.exe
```

首次运行会弹出「选择安装位置」：

- 默认 `D:\物理复习提纲阅读器`（没有 D 盘时默认“文档”）
- 可以点「浏览…」换任意文件夹
- 安装后自动创建桌面快捷方式，以后双击直接启动
- 如果桌面图标显示成空白文件：双击 `程序\放到桌面.cmd` 重建快捷方式。图标会复制到 `C:\Users\Public\PhysicsReader\app.ico`，绕开中文路径导致的 Windows 图标读取失败

要求：Windows 10/11、系统里有 Microsoft Edge、首次安装约 200 MB 空闲空间。
exe 没有代码签名，SmartScreen 提示时点「更多信息 → 仍要运行」。

### 本地网页版

```bash
cd 发布/网页版
python -m http.server 8080 --bind 127.0.0.1
# 浏览器打开 http://127.0.0.1:8080/
```

也可以双击 `发布/网页版/index.html` 直接打开，但 `file://` 下「导出当前页 PNG」会受 canvas 限制，完整功能建议走 HTTP。

## 使用指南

### 课程与文档

左侧顶部「课程」下拉切换两门课；「文档」下拉切换教材、题解、课件、讲义。
两门课分别记住上次的文档和页码，切换回来会恢复原位。

### 卡片跳转

每张卡片下方是页码链接：

```
教材 pp.43–45  ·  讲义 pp.14–20
```

- 点「教材」→ 右侧跳到教材对应页
- 点「讲义」→ 跳到课堂讲义对应页
- 热统 §2.8、§3.6、§3.8 是补充材料，讲义没有对应页，但教材链接仍然可用
- 量子力学的式号/图号/习题号链接也是同一套机制

### 反向定位

右侧翻到某页后，状态栏会显示「对应卡片：§x.y …」。
点顶栏「定位卡片」或直接点状态栏文字，左侧会滚到该卡片并高亮。

### 搜索、目录、滑杆

- **搜索**：跨两门课搜索 81 张卡片的标题、概念和正文，点结果直接跳页
- **目录**：按文档列出全部小节，点击跳页；热统同时列教材和讲义
- **滑杆**：右侧底部拖动，快速翻长文档
- **滚轮翻页**：先正常滚动当前页，滚到页底继续向下翻下一页、页顶继续向上翻上一页
- **箭头翻页**：右侧页面左右边缘的箭头按钮可点击翻页，底部实时显示当前页 / 总页数
- **专注**：隐藏左侧提纲，全屏看图
- **提纲全屏**：点顶栏「提纲全屏」或按 `O`，隐藏整个右侧讲义/课本区，提纲占满内容区；再点「显示讲义」或按 `O` 恢复
- **移动端**：宽度 ≤820px 时自动切换为单视图，底部「提纲 / 讲义」标签切换；顶部只保留文档选择与「更多」菜单，左右滑动可翻讲义页

### 书签、笔记、高亮

- 顶栏 `☆` 收藏当前页，「学习」抽屉查看/跳转
- 「笔记」按页保存，可导出/备份
- 「高亮」进入框选模式，在页面上拖框；点击已有高亮删除
- 数据保存在浏览器 localStorage（网页版）或 `程序\edgeprofile`（安装版）

### 进度与备份

「学习」→「统计」：

- 查看书签、笔记、高亮、已访问页数
- 导出当前页 PNG
- 备份/恢复学习数据 JSON

## 快捷键

| 按键 | 功能 |
|---|---|
| `←` / `→` | 上一页 / 下一页 |
| `Ctrl+1` / `Ctrl+2` | 切量子力学 / 热统 |
| `[` / `]` | 上一份 / 下一份文档 |
| `G` | 跳到指定页 |
| `+` / `-` / `0` | 放大 / 缩小 / 适宽 |
| `B` | 收藏当前页 |
| `H` | 框选高亮 |
| `N` | 打开笔记 |
| `T` | 章节目录 |
| `F` | 专注模式 |
| `O` | 隐藏 / 显示右侧讲义区 |
| `/` 或 `Ctrl+K` | 全局搜索 |
| `Esc` | 关闭面板 / 退出高亮 |

## 技术实现

### 架构

```
┌─────────────────────────────────────────────────┐
│ index.html 顶栏 / 文档选择 / 页码 / 学习抽屉      │
│  ├─ iframe: outline_qm.html / outline_thermo.html│
│  │    └─ 卡片、搜索、折叠、暗色切换               │
│  └─ 右侧: pageImg（WebP）+ 高亮层 + 滑杆          │
└─────────────────────────────────────────────────┘
        ▲ postMessage                    ▲ localStorage
        │ open-doc / reveal-card         │ 进度/书签/笔记/高亮/布局
```

- 纯 HTML/CSS/JavaScript，无框架、无构建步骤、无后端
- 提纲在 iframe 里，父页面通过 `postMessage` 通信
- 页面图按 `docs/pages/<docId>/p%04d.webp` 命名
- 文档、卡片、习题映射都在 `data/manifest_*.json` 和 `data/search_index.js`

### 数据结构

文档：

```json
{
  "id": "thermo-book",
  "kind": "book",
  "title": "教材 · 汪志诚《热力学·统计物理》（第六版）",
  "pages": 340,
  "offset": 15,
  "pageDir": "docs/pages/thermo-book",
  "pagePattern": "p%04d.webp"
}
```

卡片（热统同时带教材和讲义）：

```json
{
  "id": "s22",
  "label": "§2.2 麦克斯韦关系的简单应用",
  "doc": "thermo-2",
  "start": 14,
  "end": 20,
  "printed": "14–20",
  "bookDoc": "thermo-book",
  "bookStart": 58,
  "bookEnd": 60,
  "bookPrinted": "43–45"
}
```

链接协议：

```js
// 提纲 → 阅读器
{ type: "open-doc", doc: "thermo-book", page: 58, end: 60, printed: "43–45" }

// 阅读器 → 提纲
{ type: "reveal-card", card: "s22" }
{ type: "theme", dark: true }
```

### 存储键

| 键 | 内容 |
|---|---|
| `qm.reader.v2.qm` | 量子力学上次文档/页码 |
| `qm.reader.v2.thermo` | 热统上次文档/页码 |
| `phys.study.v1` | 书签、笔记、高亮、访问记录 |
| `phys.layout.v1` | 分栏宽度、缩放、上次课程、专注状态 |

旧版 `qm.reader.v1` 会在首次打开时自动迁移到 `qm.reader.v2.qm`。

### Windows 启动器

`程序/物理复习提纲阅读器.lnk` 直接调用系统已签名的 Edge，用应用模式打开本地页面。旧的 `QMLauncher.exe` 未签名，会被 Windows SmartScreen 拦截，已改名为 `QMLauncher.exe.disabled`，`打开阅读器.cmd` 也改为启动该快捷方式。

```
--app="file:///.../renderer/index.html"
--user-data-dir=".../edgeprofile"
--allow-file-access-from-files
--no-first-run --no-default-browser-check
--disable-component-update --disable-background-networking --disable-sync
```

`--user-data-dir` 固定在程序目录，所以进度跟着文件夹走。
安装版 `Bootstrapper.cs` 额外负责解压、选路径、建快捷方式和记录安装位置；快捷方式会调用 Edge 应用模式，并把 `app.ico` 复制到 `C:\Users\Public\PhysicsReader` 后再写入图标路径，避免中文路径下显示空白文件。

## 目录结构

```
物理复习提纲合集/
├─ 程序/                          Windows 本机阅读器
│  ├─ 物理复习提纲阅读器.lnk      推荐入口（调用已签名的 Edge）
│  ├─ QMLauncher.exe.disabled     旧启动器（未签名，已停用）
│  ├─ edgeprofile/                本机进度（gitignore）
│  └─ resources/app/
│     ├─ renderer/                index.html / app.js / app.css / 两份 outline
│     │  ├─ homework_solutions.html     作业与题解独立板块（12 份）
│     │  ├─ homework_momentum.html      动量空间四题题解
│     │  ├─ solutions_qm_uncertainty.html  不确定原理小测解答
│     │  ├─ solutions_qm_central.html   有心力场作业解答
│     │  ├─ solutions_thermo_ch3.html   第三章相变习题详解
│     │  ├─ solutions_thermo_ch4.html   第四章多元系习题详解
│     │  ├─ thermo_ch6_solutions.html   第六章近独立粒子习题详解
│     │  ├─ qm_spin_quiz_solutions.html 自旋小测 8 题详解
│     │  ├─ qm_hydrogen_fine_solutions.html 氢原子精细结构 3 题
│     │  ├─ qm_perturbation_hw_solutions.html 微扰作业 4 题详解
│     │  ├─ thermo_ch8_solutions.html   第八章玻色/费米统计习题详解
│     │  ├─ thermo_ch7_solutions.html   第七章玻尔兹曼统计习题选讲
│     │  ├─ thermo_statistics_guide.html  统计 6–8 章学习指南
│     │  ├─ thermo_ppt_map.html         PPT—教材—指南逐页对照
│     │  ├─ hydrogen_clouds.html        氢原子电子云五轨道
│     │  ├─ hydrogen_clouds_code.html   左图右码代码版
│     │  └─ hydrogen/                   五张电子云 WebP
│     ├─ data/                    manifest + search_index
│     └─ docs/pages/              1824 张 WebP
├─ HTML/                          两份单文件可打印提纲
├─ 发布/
│  ├─ 安装版/                     安装包说明（exe 在 Releases）
│  ├─ 网页版/                     网页版本地副本
│  ├─ 氢原子电子云.pdf             5 页左图右码 PDF
│  └─ 氢原子电子云.pptx            10 页公式版汇报 PPT
├─ docs/                          GitHub Pages 发布目录
│  ├─ index.html                  入口（跳 app/renderer/index.html）
│  ├─ app/                        网页版全部资源
│  └─ screenshots/                README 截图
├─ 构建/
│  ├─ 自检.py
│  ├─ 生成搜索索引.py
│  ├─ 生成热统教材链接.py
│  ├─ 生成氢原子电子云.py
│  ├─ 生成氢原子汇报PPT.py
│  ├─ 添加氢原子公式页.py
│  └─ 安装器/Bootstrapper.cs
├─ README.md
└─ 说明.txt
```

## 构建与维护

### 本地预览

```bash
python -m http.server 8080 --bind 127.0.0.1
# http://127.0.0.1:8080/  （在 发布/网页版 或 docs 目录执行）
```

### 数据自检

```bash
python 构建/自检.py
```

检查：页面图数量、manifest 页数、卡片页码越界、提纲链接、搜索索引。

### 修改提纲后

1. 改 `renderer/outline_*.html`
2. 重新生成搜索索引：

```bash
python 构建/生成搜索索引.py
```

3. 热统教材/讲义链接如有变化：

```bash
python 构建/生成热统教材链接.py
```

4. 同步到 `docs/` 和 `发布/网页版/`，提交推送。

### 安装器

源码在 `构建/安装器/Bootstrapper.cs`，用 .NET Framework 的 `csc` 编译，资源里嵌入网页版 zip。改完重新编译即可。

## 部署

当前 GitHub Pages 配置：

- 分支：`main`
- 目录：`/docs`
- 地址：<https://thunderauthur-source.github.io/physics-review-reader/>

更新网页：

```bash
# 修改 发布/网页版 后同步到 docs（保留 docs/screenshots）
robocopy 发布\网页版 docs /E
git add docs
git commit -m "web: update"
git push
```

Pages 约 30 秒后自动重建。

也可以部署到 Cloudflare Pages / Netlify / 任意静态服务器：把 `发布/网页版` 整个目录上传即可。仓库里的 `_headers`、`robots.txt` 用于禁止搜索引擎收录（GitHub Pages 只认 `robots.txt`）。

## 已知限制

- 教材/课件是扫描图，没有 OCR，**不能在全页文字里搜索**；搜索范围是提纲卡片
- 热统是卡片级页码，还没有做到「式号/图号/习题号」级别的细粒度链接
- 网页版进度存在浏览器 localStorage，**换浏览器/换设备不同步**
- 单文件 HTML 只包含提纲本身，教材/讲义页链接不会打开 PDF；需要页码跳转请用网页版或阅读器
- 单文件 HTML 暂未加入二次元主题与表情包；网页版/阅读器已生效，后续可按需内联
- 手机窄屏为单视图 + 底部「提纲 / 讲义」切换；框选高亮、缩放等精细操作仍建议桌面
- 公开仓库包含教材/课件扫描件，存在版权风险（见下）

## 常见问题

**打不开 / 白屏？**
确认网址是 Pages 地址而不是 GitHub 仓库地址；首次加载等几秒，刷新一次。安装版确认整个文件夹已解压，且系统有 Edge。

**SmartScreen 拦截？**
安装包没有代码签名。点「更多信息」→「仍要运行」。

**进度丢了？**
网页版清理浏览器数据会清掉 localStorage；安装版检查 `程序\edgeprofile` 是否被删。建议用「学习 → 备份学习数据」定期导出。

**能打印吗？**
`HTML/` 下有两份单文件提纲，浏览器打开直接打印；阅读器里也可以导出当前页 PNG。

**能加别的课吗？**
可以。复制一份 `outline_*.html` 和 manifest，按同样结构加 `docs/pages/<docId>`，再在 `app.js` 的 `COURSES` 里注册。

## 分享与 Star

如果这个项目对同学有用，最方便的分享方式是**网页版链接**，别人点开就能用，不用下载：

```
https://thunderauthur-source.github.io/physics-review-reader/
```

<p align="center">
  <img src="docs/screenshots/share-qr.png" width="200" alt="扫码打开网页版">
</p>

仓库的社交预览图在 `docs/screenshots/social-preview.png`（1280×640）。
在 GitHub 仓库 **Settings → General → Social preview** 上传它，别人把仓库链接发到微信/QQ/Twitter 时，卡片会显示这张图而不是默认头像。

### 群聊 / 班级群

> 做了个物理复习阅读器，左边点提纲卡片、右边直接跳教材/讲义对应页，量子力学和热统都能用。
> 网页直接开：https://thunderauthur-source.github.io/physics-review-reader/
> 不用安装；觉得有用的话 GitHub 点个 Star：https://github.com/thunderauthur-source/physics-review-reader

### 朋友圈 / QQ 空间

> 期末复习做了个「提纲 ↔ 教材/讲义」双向跳转的阅读器，量子力学 + 热力学统计物理，1780 页资料。
> 在线直接用：https://thunderauthur-source.github.io/physics-review-reader/
> 开源在 GitHub，欢迎 Star ⭐

### 知乎 / 论坛 / Reddit

可以写成「复习工具分享」而不是纯广告，正文里说明：

- 解决什么问题：提纲和教材页码来回翻
- 有什么功能：卡片跳页、反向定位、搜索、书签、笔记、高亮
- 在线地址 + 源码地址
- 说明资料版权，不提供打包下载

英文一句话简介：

> A browser-based study reader that links review-note cards to the exact pages of textbooks, lecture slides and solution manuals. Static, offline-friendly, no backend.

### 怎么点 Star

1. 打开 <https://github.com/thunderauthur-source/physics-review-reader>
2. 登录 GitHub
3. 点右上角 **⭐ Star**（手机网页也可以）

Star 只是收藏和扩散，不会解锁任何功能。不要买 Star 或到无关群里刷链接，容易被举报，也违背 GitHub 的使用规则。

### 分享时的注意

- 优先发**网页版链接**，不要一上来发 137 MB 安装包
- 只发物理/学习相关的群，遵守群规，别刷屏
- 仓库里有教材、课件扫描件，公开传播有版权风险；建议只发给同学，不要做成公开推广资源
- 如果对方打不开 `github.io`，可以换成 Cloudflare Pages 部署，或让对方用安装版

## 版本

**v1.0**（2026-10-24）

- 量子力学 1015 页 + 热统 765 页，共 1780 页
- 81 张提纲卡片、31 个文档
- WebP 页面图、全局搜索、书签/笔记/高亮、教材/讲义双链接
- 在线网页版 + Windows 单文件安装版

**2026-10 内容增强**（未单独发版）

- 81 张卡片全部补齐 8–40 步完整推导，共 1383 步
- 三套独立遮罩、知识点弹卡、本地 KaTeX、点击高亮
- 二次元主题与溟月表情包
- 单文件 HTML 同步并内联 KaTeX，可离线双击打开

**2026-11 拓展 DLC**

- 动量空间四题完整题解
- 氢原子电子云五轨道图、代码版与生成脚本
- 5 页左图右码 PDF；10 页公式版汇报 PPT（含备注，约 4 分 40 秒）

## 版权声明

教材、课件、习题解答的版权归原作者与出版社所有。本仓库仅用于个人复习存档，**不构成对这些资料的再授权**，请勿商用或公开传播。如有侵权，请联系删除。

提纲中的表情包为溟月（© 上善无形）／女仆版 ZipZipPipe 的 AI 生成二创，依 **CC BY-NC-SA 4.0** 使用：署名原作者、非商业使用、二创需同协议共享。原图与压缩版说明见 `大肥鱼图片包/说明.txt` 和 `程序/resources/app/renderer/mascot/CREDITS.txt`。

代码部分可自由参考、修改；资料部分不随代码授权。
