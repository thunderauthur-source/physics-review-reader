# -*- coding: utf-8 -*-
"""Build the 6-8 chapter statistical physics study guide."""
import base64
import html
import math
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "thermo_statistics_guide.html"

# ---------------------------------------------------------------- svg
def svg_figure(title, xlabel, ylabel, curves, xmin, xmax, ymin, ymax, caption, xticks=None):
    W, H = 760, 300
    left, right, top, bottom = 64, 24, 26, 50
    pw, ph = W - left - right, H - top - bottom

    def X(x):
        return left + (x - xmin) / (xmax - xmin) * pw

    def Y(y):
        return top + (ymax - y) / (ymax - ymin) * ph

    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(title)}">',
             f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>']
    for i in range(5):
        y = ymin + (ymax - ymin) * i / 4
        parts.append(f'<line x1="{left}" y1="{Y(y):.1f}" x2="{W-right}" y2="{Y(y):.1f}" stroke="#edf3f1" stroke-width="1"/>')
    xt = xticks or [xmin + (xmax - xmin) * i / 4 for i in range(5)]
    for x in xt:
        parts.append(f'<line x1="{X(x):.1f}" y1="{top}" x2="{X(x):.1f}" y2="{H-bottom}" stroke="#edf3f1" stroke-width="1"/>')
    parts.append(f'<line x1="{left}" y1="{H-bottom}" x2="{W-right}" y2="{H-bottom}" stroke="#405a56" stroke-width="1.6"/>')
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{H-bottom}" stroke="#405a56" stroke-width="1.6"/>')
    for fn, color, label, dash in curves:
        pts = []
        for i in range(181):
            x = xmin + (xmax - xmin) * i / 180
            y = fn(x)
            if math.isfinite(y):
                pts.append(f'{X(x):.2f},{Y(max(ymin, min(ymax, y))):.2f}')
        da = f' stroke-dasharray="{dash}"' if dash else ""
        parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="3"{da} stroke-linecap="round"/>')
    parts.append(f'<text x="{left+pw/2}" y="{H-14}" text-anchor="middle" font-size="14" fill="#405a56">{html.escape(xlabel)}</text>')
    parts.append(f'<text x="16" y="{top+ph/2}" transform="rotate(-90 16 {top+ph/2})" text-anchor="middle" font-size="14" fill="#405a56">{html.escape(ylabel)}</text>')
    for x in xt:
        parts.append(f'<text x="{X(x):.1f}" y="{H-bottom+19}" text-anchor="middle" font-size="11" fill="#738a85">{x:g}</text>')
    for i in range(5):
        y = ymin + (ymax - ymin) * i / 4
        parts.append(f'<text x="{left-8}" y="{Y(y)+4:.1f}" text-anchor="end" font-size="11" fill="#738a85">{y:g}</text>')
    lx, ly = left + 14, top + 12
    for i, (_, color, label, dash) in enumerate(curves):
        yy = ly + i * 20
        da = f' stroke-dasharray="{dash}"' if dash else ""
        parts.append(f'<line x1="{lx}" y1="{yy}" x2="{lx+27}" y2="{yy}" stroke="{color}" stroke-width="3"{da}/>')
        parts.append(f'<text x="{lx+34}" y="{yy+4}" font-size="12" fill="#405a56">{html.escape(label)}</text>')
    parts.append('</svg>')
    return ''.join(parts)

# ---------------------------------------------------------------- components
def sec(sid, num, title, tag, body):
    return f'''
<section class="guide-sec" id="{sid}">
  <div class="guide-head">
    <span class="gnum">{num}</span>
    <h2>{title}</h2>
    <span class="gtag">{tag}</span>
  </div>
  <div class="guide-body">
    {body}
  </div>
</section>
'''

def part(pid, kicker, title, sub):
    return f'''
<div class="part-head" id="{pid}">
  <p class="eyebrow">{kicker}</p>
  <h2>{title}</h2>
  <p>{sub}</p>
</div>
'''

def checkpoint(title, items):
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return f'''<div class="checkpoint"><b>检查点：{title}</b><ol>{lis}</ol></div>'''

def why(text):
    return f'<div class="why"><b>为什么可以这样？</b>{text}</div>'

# ---------------------------------------------------------------- figures
fig_dos = svg_figure(
    "Density of states",
    r"ε",
    r"D(ε)",
    [
        (lambda x: math.sqrt(x) / 2, "#0e6b5e", "3D 非相对论 √ε", ""),
        (lambda x: x * x / 6, "#a43c70", "3D 极端相对论 ε²", "6 5"),
    ],
    0, 4, 0, 2.8,
    r"三维自由粒子的态密度：非相对论 \(D(\epsilon)\propto\sqrt{\epsilon}\)；极端相对论 \(D(\epsilon)\propto\epsilon^2\)。",
)

fig_fermi = svg_figure(
    "Fermi occupation",
    r"(\epsilon-\mu)/kT",
    r"f(\epsilon)",
    [
        (lambda x: 1.0 if x < 0 else 0.0, "#a43c70", "T=0", "6 5"),
        (lambda x: 1 / (1 + math.exp(x)), "#0e6b5e", "T>0", ""),
    ],
    -6, 6, 0, 1.1,
    r"费米分布：零温是台阶函数；温度升高后只在 \(\epsilon=\mu\) 附近几个 \(kT\) 内变圆。",
)

fig_planck = svg_figure(
    "Planck spectrum",
    r"x=\hbar\omega/kT",
    r"U(x)/U_{\max}",
    [
        (lambda x: (x ** 3 / (math.exp(x) - 1)) / 1.42 if x > 1e-5 else 0, "#0e6b5e", "T", ""),
        (lambda x: ((x / 1.6) ** 3 / (math.exp(x / 1.6) - 1)) / 1.42 if x > 1e-5 else 0, "#a43c70", "1.6T", "6 5"),
    ],
    0, 10, 0, 1.05,
    r"普朗克谱：温度升高时峰值向高频移动、总能量按 \(T^4\) 增大。形状由 \(x^3/(e^x-1)\) 决定。",
)

fig_bec = svg_figure(
    "Bose-Einstein condensation",
    r"T/T_c",
    r"n_0/n",
    [
        (lambda x: max(0.0, 1 - x ** 1.5) if x <= 1 else 0.0, "#0e6b5e", "凝聚体比例", ""),
    ],
    0, 1.2, 0, 1.05,
    r"理想玻色气体：\(T\lt T_c\) 时宏观粒子数进入 \(\epsilon=0\)，凝聚体比例 \(n_0/n=1-(T/T_c)^{3/2}\)。",
)

fig_twolevel = svg_figure(
    "Two-level populations",
    r"kT/\Delta",
    "population",
    [
        (lambda x: 1 / (math.exp(1 / x) + 1), "#0e6b5e", "上能级 p₂", ""),
        (lambda x: 1 - 1 / (math.exp(1 / x) + 1), "#a43c70", "下能级 p₁", "6 5"),
    ],
    0.05, 5, 0, 1.05,
    r"二能级系统：低温时几乎全在下能级；高温时两个能级各占一半。",
)

# ---------------------------------------------------------------- body
body = r'''
<body>

<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a>
      <span>/</span>
      <a href="outline_thermo.html">热力学·统计物理</a>
      <span>/</span>
      <span>统计部分学习指南</span>
    </div>
    <p class="kicker">Statistical Physics · From Counting to Grand Partition Function</p>
    <h1>统计物理 6–8 章，一步一步学</h1>
    <p class="sub">给“前面没太听懂、但现在要跟第八章”的版本：第 6 章学会数状态，第 7 章学会用配分函数，第 8 章学会巨配分函数和玻色/费米统计。每个概念先讲物理图像，再推公式，最后给检查点。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="outline_thermo.html">← 返回热力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="thermo_ppt_map.html">PPT—教材—指南对照</a>
    </div>
    <div class="hero-meta">
      <span>第 6–8 章</span>
      <span>从态数到巨配分函数</span>
      <span>可当作 10 天自学讲义</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="学习指南快速导航">
  <div class="quicknav-in">
    <span class="qn-label">路线</span>
    <a class="qlink" href="#symbols">符号表</a>
    <a class="qlink" href="#toolkit">工具箱</a>
    <a class="qlink" href="#ch6">第6章 数状态</a>
    <a class="qlink" href="#ch7">第7章 配分函数</a>
    <a class="qlink" href="#ch8">第8章 巨配分函数</a>
    <a class="qlink" href="#map">一条线</a>
    <a class="qlink" href="#plan">10 天计划</a>
    <a class="qlink" href="#selftest">自测</a>
  </div>
</nav>

<main class="page">

  <section class="intro panel" aria-labelledby="introTitle">
    <p class="eyebrow">Before You Start</p>
    <h2 id="introTitle">先看清整门课的地图</h2>
    <div class="intro-grid">
      <div>
        <p>统计物理不是“另一门热力学”，而是用微观状态解释热力学量。三章的分工非常清楚：</p>
        <div class="roadmap">
          <div><b>第 6 章</b><span>数微观状态 → 得到分布</span></div>
          <div><b>第 7 章</b><span>用分布/配分函数 → 算热力学量</span></div>
          <div><b>第 8 章</b><span>粒子数可变 → 巨配分函数 → 玻色/费米气体</span></div>
        </div>
        <p>把这三章看成一条流水线：<b>状态数 → 分布 → 配分函数 → 热力学量 → 具体气体</b>。任何一个环节卡住，后面都会像“突然听不懂”。</p>
      </div>
      <div>
        <div class="notation"><b>三个关键词：</b>微观状态数 \(\Omega\)、配分函数 \(Z\)、巨配分函数 \(\Xi\)。它们分别对应“数得清”“算得动”“粒子数可变”。</div>
        <div class="notation"><b>三个极限：</b>经典极限 \(e^{-\alpha}\gg1\)；高温 \(kT\gg\Delta E\)；低温 \(kT\ll\Delta E\)。每道题最后几乎都要检查一个极限。</div>
        <div class="notation"><b>一个习惯：</b>每写一个公式，旁边写清楚“固定了什么、对什么求导、适用什么统计”。</div>
      </div>
    </div>
    <div class="callout gold" style="margin-top:12px;">
      <b>怎么用这份讲义：</b>第一遍只看“物理图像”和“结果”，知道每节在干什么；第二遍跟着“推导”自己写一遍；第三遍做检查点和课后题。不要第一遍就逐行背公式。
    </div>
  </section>

  __SEC_SYMBOLS__
  __PART_TOOLKIT__
  __SEC_TOOLKIT__

  __PART_CH6__
  __SEC_61__
  __SEC_62__
  __SEC_63__
  __SEC_64__
  __SEC_65__
  __SEC_65B__

  __PART_CH7__
  __SEC_71__
  __SEC_72__
  __SEC_73__
  __SEC_74__
  __SEC_75__

  __PART_CH8__
  __SEC_81__
  __SEC_82__
  __SEC_83__
  __SEC_84__
  __SEC_85__
  __SEC_86__
  __SEC_87__
  __SEC_88__

  __PART_MAP__
  __SEC_MAP__
  __SEC_PLAN__
  __SEC_SELFTEST__
  __SEC_PITFALLS__

</main>

<footer class="foot">
  <span>热力学·统计物理 · 第 6–8 章学习指南 · 教材第六版</span>
  <span><a href="outline_thermo.html">返回热力学提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
'''

parts = {}
parts["TOOLKIT"] = part("toolkit", "Part 0 · Toolkit", "先补四个工具，不补完整数学", "斯特林、拉格朗日乘子、态密度、热力学关系。这四个够你读懂 6–8 章 80% 的公式。")
parts["CH6"] = part("ch6", "Part 1 · Chapter 6", "第 6 章：怎么数微观状态", "从“宏观态”到“分布”，再到玻尔兹曼、玻色、费米三种分布。")
parts["CH7"] = part("ch7", "Part 2 · Chapter 7", "第 7 章：配分函数与热力学量", "把第 6 章的分布变成 U、S、F、p；学会六张模型卡。")
parts["CH8"] = part("ch8", "Part 3 · Chapter 8", "第 8 章：巨配分函数与量子气体", "粒子数可变；用 \(\Xi\) 统一处理玻色/费米气体、光子气体和电子气体。")
parts["MAP"] = part("map", "Part 4 · One Line", "把三章串成一条线", "公式地图、模型卡、常见极限。")

content = {}

content["SEC_TOOLKIT"] = sec(
    "s0", "0", "四个工具：斯特林、拉格朗日、态密度、热力学关系", "工具箱",
    r'''
<p class="lead">这一节不是“数学课”，只讲后面马上会用的四件事。看不懂推导时，通常不是统计概念难，而是这四个工具里的某一个断了。</p>

<h3>工具 1：斯特林公式</h3>
<p>统计物理里的阶乘都很大，直接算不可能。用</p>
\[
\ln N!\approx N\ln N-N\qquad(N\gg1).
\]
<p>更精确一点是 \(N\ln N-N+\frac12\ln(2\pi N)\)，但统计物理通常只取前两项。它的作用是：把“排列组合”变成“可以求导的普通函数”。</p>
<div class="why"><b>什么时候用？</b>出现 \(\ln W\)、\(\ln\Omega\)、\(\ln N!\) 时。不要对 \(N!\) 直接求导，先取对数再用斯特林。</div>

<h3>工具 2：拉格朗日乘子</h3>
<p>我们要在约束</p>
\[
\sum_l a_l=N,\qquad \sum_l a_l\varepsilon_l=U
\]
<p>下，让 \(\ln\Omega\) 最大。做法是引入两个乘子 \(\alpha,\beta\)，把约束乘进去：</p>
\[
\delta\left(\ln\Omega-\alpha\sum_l a_l-\beta\sum_l a_l\varepsilon_l\right)=0.
\]
<p>对每个 \(a_l\) 求偏导，令其为零。乘子的数值最后由 \(N,U\) 的约束定出；物理上 \(\beta=1/kT\)、\(\alpha=-\mu/kT\)。</p>
<div class="why"><b>为什么可以这样做？</b>约束极值问题：在约束曲面上找驻点，等价于对“目标函数 + 乘子 × 约束”求无约束驻点。乘子的具体值不重要，重要的是消去它之后得到分布。</div>

<h3>工具 3：态密度与求和转积分</h3>
<p>能级很密时，\(\sum_l\) 可以换成积分：</p>
\[
\sum_l \rightarrow \int D(\varepsilon)d\varepsilon.
\]
<p>三维自由粒子的态密度是本节最重要的结果：</p>
\[
D(\varepsilon)d\varepsilon
=\frac{g\,2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}d\varepsilon.
\]
<p>其中 \(g\) 是自旋/内部简并度。电子 \(g=2\)；光子有两个偏振，\(g=2\)。</p>
<div class="table-wrap">
<table>
<thead><tr><th>系统</th><th>\(D(\varepsilon)\)</th><th>用途</th></tr></thead>
<tbody>
<tr><td>三维非相对论</td><td>\(\displaystyle \frac{g2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}\)</td><td>理想气体、电子气</td></tr>
<tr><td>三维极端相对论</td><td>\(\displaystyle \frac{g4\pi V}{h^3c^3}\varepsilon^2\)</td><td>光子、极端相对论粒子</td></tr>
<tr><td>二维</td><td>\(\displaystyle \frac{g2\pi L^2}{h^2}m\)</td><td>二维气体</td></tr>
<tr><td>一维</td><td>\(\displaystyle \frac{g2L}{h}\left(\frac{m}{2\varepsilon}\right)^{1/2}\)</td><td>一维势阱</td></tr>
</tbody>
</table>
</div>

<h3>工具 4：热力学关系</h3>
<p>统计部分算完 \(U,S,F\) 后，要用热力学关系收尾：</p>
\[
dU=TdS-pdV+\mu dN,
\]
\[
F=U-TS,\qquad G=F+pV,\qquad \Omega=-pV.
\]
<p>第 7 章固定 \(N\)，用 \(F\)；第 8 章粒子数可变，用巨势 \(\Omega=-kT\ln\Xi\)。这两个“势”不要混。</p>

<div class="callout gold">
<b>一份最小公式表：</b>
\[
\ln N!\approx N\ln N-N,\quad
\sum_l\to\int D(\varepsilon)d\varepsilon,\quad
D(\varepsilon)\propto\sqrt{\varepsilon}\ \text{或}\ \varepsilon^2,
\]
\[
dU=TdS-pdV+\mu dN,\quad F=U-TS,\quad \Omega=-pV.
\]
</div>

''' + checkpoint("工具箱", [
    "看到 \(\ln N!\) 会不会立刻想到斯特林公式？",
    "约束极值会不会写“目标函数 − αN − βU”的变分？",
    "三维非相对论和极端相对论的 \(D(\varepsilon)\) 分别正比于什么？",
    "第 7 章用 \(F\)，第 8 章用巨势，能不能说清区别？",
]))

content["SEC_61"] = sec(
    "s61", "6.1", "微观状态、宏观态与分布", "第6章 · 起点",
    r'''
<p class="lead">统计物理的第一个问题是：<b>在给定宏观条件下，系统可能有多少种微观状态？</b> 先把这个“数数”问题说清楚，后面的分布才有意义。</p>

<h3>宏观态与微观态</h3>
<p><b>宏观态</b>由少数几个宏观量描述：\(N,V,U,T,p,\ldots\)。<b>微观态</b>是系统的一个具体量子态：每个粒子在哪个能级、哪个量子态上。</p>
<p>例如 \(N\) 个近独立粒子，能级记作 \(\varepsilon_l\)，简并度 \(\omega_l\)。一个<b>分布</b> \(\{a_l\}\) 是说：</p>
\[
a_1\text{ 个粒子在 }\varepsilon_1,\quad
a_2\text{ 个粒子在 }\varepsilon_2,\quad\ldots
\]
<p>它必须满足</p>
\[
\sum_l a_l=N,\qquad \sum_l a_l\varepsilon_l=U.
\]
<p>给定一个分布，还可能有很多种“具体放法”；这个数目就是微观状态数 \(\Omega(\{a_l\})\)。统计物理的核心假设是：<b>孤立系平衡时，每个可及微观状态等概率</b>；因此最概然分布就是使 \(\Omega\) 最大的分布。</p>

<h3>三种粒子的计数规则</h3>
<div class="table-wrap">
<table>
<thead><tr><th>粒子</th><th>是否可分辨</th><th>每个量子态最多放几个</th><th>统计</th></tr></thead>
<tbody>
<tr><td>经典粒子（定域或稀薄气体）</td><td>可分辨/近似可分辨</td><td>不限</td><td>玻尔兹曼</td></tr>
<tr><td>玻色子</td><td>不可分辨</td><td>不限</td><td>玻色–爱因斯坦</td></tr>
<tr><td>费米子</td><td>不可分辨</td><td>最多 1 个</td><td>费米–狄拉克</td></tr>
</tbody>
</table>
</div>
<p>“可分辨”不是哲学问题，而是计数方式：经典粒子可以编号，交换两个粒子算不同微观态；全同量子粒子不能编号，交换后是同一个态。</p>

<h3>为什么先找最概然分布？</h3>
<p>\(\Omega\) 在平衡分布附近极其尖锐地取极大。对宏观系统，偏离最概然分布的概率小到可以忽略。因此：</p>
\[
\text{平衡态}\approx\text{最概然分布}.
\]
<p>这就是为什么我们可以只对 \(\ln\Omega\) 求极大，而不用处理所有分布。</p>

''' + checkpoint("6.1", [
    "宏观态和微观态的区别是什么？",
    "分布 \(\{a_l\}\) 要满足哪两个约束？",
    "经典粒子、玻色子、费米子的计数规则各有什么不同？",
    "为什么平衡态可以用最概然分布代替？",
]))

content["SEC_62"] = sec(
    "s62", "6.2", "盒中量子态与态密度", "第6章 · 计数",
    r'''
<p class="lead">这一节只做一件事：把“动量空间里有多少个量子态”算出来。它是后面所有积分的基础。</p>

<h3>三维盒子</h3>
<p>边长为 \(L\) 的立方盒子，体积 \(V=L^3\)。自由粒子波函数在边界为零，所以</p>
\[
k_x=\frac{n_x\pi}{L},\quad k_y=\frac{n_y\pi}{L},\quad k_z=\frac{n_z\pi}{L},
\qquad n_x,n_y,n_z=1,2,3,\ldots
\]
<p>动量 \(p=\hbar k\)。在 \(p\) 到 \(p+dp\) 的球壳内，动量空间体积是 \(4\pi p^2dp\)。每个量子态在动量空间占 \(h^3/V\)，所以</p>
\[
dN=g\frac{V}{h^3}4\pi p^2dp.
\]
<p>非相对论 \(\varepsilon=p^2/2m\)，\(p=\sqrt{2m\varepsilon}\)，\(dp/d\varepsilon=\sqrt{m/(2\varepsilon)}\)。代入：</p>
\[
D(\varepsilon)d\varepsilon
=g\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}d\varepsilon.
\]
<p>这就是最常用的三维态密度。</p>

<figure class="figure">__FIG_DOS__<figcaption>三维自由粒子的态密度：非相对论按 \(\sqrt{\varepsilon}\) 增长，极端相对论按 \(\varepsilon^2\) 增长。高能区相对论态密度增长更快。</figcaption></figure>

<h3>一维、二维、极端相对论</h3>
<div class="table-wrap">
<table>
<thead><tr><th>情形</th><th>态密度</th><th>关键</th></tr></thead>
<tbody>
<tr><td>三维非相对论</td><td>\(\displaystyle g\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}\)</td><td>球壳 \(4\pi p^2dp\)</td></tr>
<tr><td>一维</td><td>\(\displaystyle g\frac{2L}{h}\left(\frac{m}{2\varepsilon}\right)^{1/2}\)</td><td>\(p=\pm\sqrt{2m\varepsilon}\) 两个方向</td></tr>
<tr><td>二维</td><td>\(\displaystyle g\frac{2\pi L^2}{h^2}m\)</td><td>圆环 \(2\pi p\,dp\)，结果与 \(\varepsilon\) 无关</td></tr>
<tr><td>极端相对论</td><td>\(\displaystyle g\frac{4\pi V}{h^3c^3}\varepsilon^2\)</td><td>\(\varepsilon=cp\)，\(dp=d\varepsilon/c\)</td></tr>
</tbody>
</table>
</div>

<div class="why"><b>\(g\) 是什么？</b>内部自由度（自旋、偏振）带来的简并。电子 \(g=2\)；光子两个偏振 \(g=2\)。做电子气题时漏掉 \(g=2\)，费米能会差 \(2^{2/3}\)。</div>

''' + checkpoint("6.2", [
    "为什么每个量子态在动量空间占 \(h^3/V\)？",
    "三维非相对论态密度为什么是 \(\sqrt{\varepsilon}\)？",
    "一维为什么会出现两个方向？",
    "二维态密度为什么与能量无关？",
]))

content["SEC_63"] = sec(
    "s63", "6.3", "玻尔兹曼分布：完整推导", "第6章 · 核心",
    r'''
<p class="lead">这是第 6 章最重要的推导。目标不是背 \(a_l=\omega_l e^{-\alpha-\beta\varepsilon_l}\)，而是知道它从“数排列 + 两个约束”来。</p>

<h3>第一步：写微观状态数</h3>
<p>经典可分辨粒子，第 \(l\) 个能级有 \(\omega_l\) 个量子态，放 \(a_l\) 个粒子。每个粒子有 \(\omega_l\) 种选择，再除以同能级粒子的排列 \(a_l!\)：</p>
\[
\Omega=N!\prod_l\frac{\omega_l^{a_l}}{a_l!}.
\]
<p>取对数并用斯特林：</p>
\[
\ln\Omega
=N\ln N-\sum_l a_l\ln\frac{a_l}{\omega_l}.
\]

<h3>第二步：加约束，做变分</h3>
<p>约束是</p>
\[
\sum_l a_l=N,\qquad \sum_l a_l\varepsilon_l=U.
\]
<p>引入 \(\alpha,\beta\)，令</p>
\[
\delta\left(\ln\Omega-\alpha\sum_l a_l-\beta\sum_l a_l\varepsilon_l\right)=0.
\]
<p>对 \(a_l\) 求偏导：</p>
\[
\frac{\partial\ln\Omega}{\partial a_l}
=-\ln\frac{a_l}{\omega_l}.
\]
<p>所以</p>
\[
-\ln\frac{a_l}{\omega_l}-\alpha-\beta\varepsilon_l=0.
\]

<h3>第三步：解出分布</h3>
\[
\boxed{a_l=\omega_l e^{-\alpha-\beta\varepsilon_l}}.
\]
<p>这就是玻尔兹曼分布。乘子由约束定出：</p>
\[
N=e^{-\alpha}\sum_l\omega_l e^{-\beta\varepsilon_l}
=e^{-\alpha}Z_1,
\]
<p>其中</p>
\[
\boxed{Z_1=\sum_l\omega_l e^{-\beta\varepsilon_l}}
\]
<p>叫单粒子配分函数。于是</p>
\[
e^{-\alpha}=\frac{N}{Z_1}.
\]

<h3>第四步：\(\alpha,\beta\) 的物理意义</h3>
<p>与热力学比较可得</p>
\[
\beta=\frac{1}{kT},\qquad \alpha=-\frac{\mu}{kT}.
\]
<p>所以玻尔兹曼分布也可以写成</p>
\[
a_l=\omega_l e^{(\mu-\varepsilon_l)/(kT)}.
\]
<p>\(\mu\) 是化学势：粒子数增加一个所需的自由能代价。\(\mu\) 越大，高能级越容易被占据。</p>

<h3>第五步：经典极限</h3>
<p>当</p>
\[
e^{-\alpha}=\frac{N}{Z_1}\gg1
\]
<p>时，每个量子态上的平均粒子数远小于 1，玻色/费米分布都退化为玻尔兹曼分布。这个条件也叫“非简并条件”。</p>

''' + checkpoint("6.3", [
    "\(\Omega=N!\prod \omega_l^{a_l}/a_l!\) 里的 \(N!\) 和 \(a_l!\) 各代表什么？",
    "为什么对 \(\ln\Omega\) 求极值，而不是对 \(\Omega\) 本身？",
    "\(\alpha\) 和 \(\mu\) 的符号关系是什么？",
    "经典极限 \(e^{-\alpha}\gg1\) 的物理意思是什么？",
]))

content["SEC_64"] = sec(
    "s64", "6.4", "玻色与费米分布：只换计数", "第6章 · 三种统计",
    r'''
<p class="lead">玻色/费米分布的推导和玻尔兹曼完全一样，唯一区别是“微观状态数 \(\Omega\)”的计数公式。不要把三套推导分开背。</p>

<h3>玻色子计数</h3>
<p>\(a_l\) 个不可分辨粒子放进 \(\omega_l\) 个量子态，每个态不限个数。把 \(a_l\) 个球和 \(\omega_l-1\) 个隔板排列：</p>
\[
\Omega_{\rm BE}
=\prod_l\frac{(a_l+\omega_l-1)!}{a_l!(\omega_l-1)!}.
\]

<h3>费米子计数</h3>
<p>每个量子态最多一个粒子，从 \(\omega_l\) 个态中选 \(a_l\) 个：</p>
\[
\Omega_{\rm FD}
=\prod_l\frac{\omega_l!}{a_l!(\omega_l-a_l)!}.
\]

<h3>同样的拉格朗日变分</h3>
<p>把 \(\ln\Omega_{\rm BE/FD}\) 代入同样的约束变分，得到</p>
\[
\boxed{
a_l^{\rm BE}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}-1}
}
\]
\[
\boxed{
a_l^{\rm FD}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}+1}
}
\]
<p>与玻尔兹曼分布相比，分母多了 \(\mp1\)。这一个符号就是量子统计关联的全部来源。</p>

<div class="table-wrap">
<table>
<thead><tr><th>统计</th><th>分布</th><th>一个量子态最多几个</th><th>经典极限</th></tr></thead>
<tbody>
<tr><td>玻尔兹曼</td><td>\(\omega_l e^{-\alpha-\beta\varepsilon_l}\)</td><td>不限</td><td>本身</td></tr>
<tr><td>玻色–爱因斯坦</td><td>\(\omega_l/(e^{\alpha+\beta\varepsilon_l}-1)\)</td><td>不限</td><td>\(e^{-\alpha}\gg1\) 时回到玻尔兹曼</td></tr>
<tr><td>费米–狄拉克</td><td>\(\omega_l/(e^{\alpha+\beta\varepsilon_l}+1)\)</td><td>1</td><td>\(e^{-\alpha}\gg1\) 时回到玻尔兹曼</td></tr>
</tbody>
</table>
</div>

<h3>为什么费米分布不能超过 1？</h3>
<p>费米分布的分母 \(e^{\alpha+\beta\varepsilon}+1\) 永远大于 1，所以每个量子态的平均粒子数小于 1。这正是泡利不相容原理的统计表现。</p>

''' + checkpoint("6.4", [
    "玻色和费米计数公式的区别在哪里？",
    "为什么费米分布的分母是 \(+1\)，玻色是 \(-1\)？",
    "经典极限下三种分布为什么一致？",
    "费米分布如何体现泡利原理？",
]))

content["SEC_65"] = sec(
    "s65", "6.5", "第 6 章解题模板", "第6章 · 收口",
    r'''
<p class="lead">第 6 章题目基本只有两类：<b>算态数</b>和<b>推分布</b>。套下面四步即可。</p>

<h3>模板：态数题</h3>
<ol class="steps">
  <li><div class="step-title">写 \(dN=(gV/h^3)d^3p\)</div><div class="step-body">先判断维度，选 \(d^3p\)、\(d^2p\) 或 \(dp\)。</div></li>
  <li><div class="step-title">换能量变量</div><div class="step-body">用 \(\varepsilon(p)\) 把 \(p\) 和 \(dp\) 换成 \(\varepsilon,d\varepsilon\)。</div></li>
  <li><div class="step-title">检查简并度</div><div class="step-body">电子 \(g=2\)，光子 \(g=2\)，无自旋粒子 \(g=1\)。</div></li>
  <li><div class="step-title">检查量纲/极限</div><div class="step-body">\(D(\varepsilon)d\varepsilon\) 是态数，必须无量纲；低能/高能行为是否合理。</div></li>
</ol>

<h3>模板：分布题</h3>
<ol class="steps">
  <li><div class="step-title">写 \(\Omega\)</div><div class="step-body">可分辨、玻色、费米，三选一。</div></li>
  <li><div class="step-title">取对数 + 斯特林</div><div class="step-body">把阶乘变成 \(a\ln a\)。</div></li>
  <li><div class="step-title">加约束变分</div><div class="step-body">\(\delta(\ln\Omega-\alpha N-\beta U)=0\)。</div></li>
  <li><div class="step-title">解出 \(a_l\) 并定乘子</div><div class="step-body">用 \(N=e^{-\alpha}Z_1\) 或 \(e^{-\alpha}\ll1\) 讨论。</div></li>
</ol>

<h3>一个必须会的小例子</h3>
<p>求三维非相对论自由粒子的态密度。按模板：</p>
\[
dN=g\frac{V}{h^3}4\pi p^2dp,\quad
p=\sqrt{2m\varepsilon},\quad
dp=\sqrt{\frac{m}{2\varepsilon}}d\varepsilon.
\]
\[
D(\varepsilon)d\varepsilon
=g\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}d\varepsilon.
\]

<div class="callout pink">
<b>第 6 章最常见的四个错误：</b>
<ul>
<li>一维态数漏掉 \(p=\pm\) 两个方向；</li>
<li>电子态密度漏掉 \(g=2\)；</li>
<li>斯特林展开时把 \(-N\) 项丢了，导致熵差常数；</li>
<li>把“最概然分布”当成“每个微观状态的概率”。</li>
</ul>
</div>

''' + checkpoint("6.5", [
    "拿到一道态数题，第一步写什么？",
    "分布题里 \(\alpha,\beta\) 通过什么定出？",
    "电子和光子的简并度各是多少？",
    "为什么一维态数有两个方向？",
]))

content["SEC_71"] = sec(
    "s71", "7.1", "从微正则到正则：配分函数从哪里来", "第7章 · 桥",
    r'''
<p class="lead">第 6 章找的是“最概然分布”；第 7 章换一个更方便的出发点：把系统放在恒温大热源里，求它处于某个微观态的概率。这样得到的配分函数，是后面所有计算的引擎。</p>

<h3>恒温系统：为什么是指数分布？</h3>
<p>系统 \(S\) 与大热源 \(R\) 接触，总能量 \(E_0\) 固定。系统处于微观态 \(s\)（能量 \(E_s\)）时，热源有 \(\Omega_R(E_0-E_s)\) 个状态。系统处于 \(s\) 的概率正比于热源的状态数：</p>
\[
P_s\propto\Omega_R(E_0-E_s).
\]
<p>热源很大，做展开：</p>
\[
\ln\Omega_R(E_0-E_s)
\approx\ln\Omega_R(E_0)-\frac{\partial\ln\Omega_R}{\partial E}E_s.
\]
<p>而 \(\partial\ln\Omega_R/\partial E=1/(kT)\)，所以</p>
\[
P_s\propto e^{-\beta E_s},\qquad \beta=\frac{1}{kT}.
\]
<p>归一化后：</p>
\[
\boxed{P_s=\frac{e^{-\beta E_s}}{Z}},\qquad
\boxed{Z=\sum_s e^{-\beta E_s}}.
\]
<p>\(Z\) 叫配分函数。它不是“概率”，而是所有玻尔兹曼因子的总和；概率是某一项除以 \(Z\)。</p>

<div class="why"><b>为什么叫“配分”：</b>\(Z\) 把总概率“分配”到各个微观态；\(e^{-\beta E_s}/Z\) 就是分给状态 \(s\) 的份额。</div>

<h3>三种系统，三种 Z</h3>
<ul>
<li><b>定域/可分辨粒子：</b>\(Z=Z_1^N\)，其中 \(Z_1\) 是单粒子配分函数。</li>
<li><b>非定域气体：</b>\(Z=Z_1^N/N!\)，除以 \(N!\) 避免交换粒子被重复计数。</li>
<li><b>有相互作用的系统：</b>不能简单写成 \(Z_1^N\)，必须对整个系统的能级求和。第 7 章主要处理近独立粒子，所以前两种够用。</li>
</ul>

''' + checkpoint("7.1", [
    "为什么恒温系统的概率是 \(e^{-\beta E_s}/Z\)？",
    "\(Z\) 和 \(P_s\) 的区别是什么？",
    "定域粒子和非定域气体的 \(Z\) 差什么？",
    "为什么非定域气体要除以 \(N!\)？",
]))

content["SEC_72"] = sec(
    "s72", "7.2", "从 Z 到热力学量：五条公式", "第7章 · 核心",
    r'''
<p class="lead">配分函数之所以重要，是因为所有热力学量都能从 \(\ln Z\) 的偏导得到。这一节只记五条，但要会解释每一条固定了什么。</p>

<h3>五条公式</h3>
\[
F=-kT\ln Z
\]
\[
U=-\frac{\partial\ln Z}{\partial\beta}
\]
\[
S=\frac{U-F}{T}
\]
\[
p=-\left(\frac{\partial F}{\partial V}\right)_T
=\frac{1}{\beta}\left(\frac{\partial\ln Z}{\partial V}\right)_T
\]
\[
C_V=\left(\frac{\partial U}{\partial T}\right)_V
\]

<p>如果是近独立粒子，\(Z=Z_1^N\) 或 \(Z_1^N/N!\)，于是可以写成单粒子形式：</p>
\[
U=-N\frac{\partial\ln Z_1}{\partial\beta},
\qquad
p=\frac{N}{\beta}\frac{\partial\ln Z_1}{\partial V}.
\]
<p>这两个式子是第 7 章做题的“主力”。</p>

<h3>为什么 \(F=-kT\ln Z\)？</h3>
<p>由统计定义 \(S=k\ln\Omega\) 和 \(F=U-TS\)，可以推出 \(F=-kT\ln Z\)。更直观地看：\(Z\) 是“有效可及状态数”，\(\ln Z\) 是它的对数；自由能就是 \(-kT\) 乘这个对数。</p>

<h3>一个常用检查</h3>
<p>对理想气体，\(Z_1\propto V\)，所以</p>
\[
p=\frac{N}{\beta}\frac{\partial\ln Z_1}{\partial V}
=\frac{N}{\beta}\frac{1}{V}
=\frac{NkT}{V}.
\]
<p>这就是理想气体物态方程。看到 \(Z_1\propto V\)，应立刻能想到 \(pV=NkT\)。</p>

''' + checkpoint("7.2", [
    "\(F=-kT\ln Z\) 里 \(Z\) 是系统配分函数还是单粒子配分函数？",
    "\(U=-\partial_\beta\ln Z\) 固定了什么变量？",
    "为什么 \(Z_1\propto V\) 会给出 \(pV=NkT\)？",
    "定域和非定域系统的 \(F\) 有什么差别？",
]))

content["SEC_73"] = sec(
    "s73", "7.3", "理想气体、能量均分与外场", "第7章 · 标准模型",
    r'''
<p class="lead">这一节把第 7 章的公式用在三个最常见的场景：平动、能量均分、外场中的经典粒子。</p>

<h3>理想气体：平动配分函数</h3>
<p>单粒子平动配分函数</p>
\[
Z_1=\frac{V}{h^3}(2\pi mkT)^{3/2}.
\]
<p>由此</p>
\[
U=\frac32NkT,\qquad pV=NkT.
\]
<p>熵（Sackur–Tetrode）为</p>
\[
S=Nk\left[
\ln\frac{V}{N}+\frac32\ln\frac{2\pi mkT}{h^2}+\frac52
\right].
\]
<p>不要死记常数；记住它来自 \(Z_1^N/N!\) 和斯特林。</p>

<h3>能量均分定理</h3>
<p>经典哈密顿量中每一个平方项（动能或势能）对平均能量的贡献都是 \(\frac12kT\)。</p>
<ul>
<li>三维平动：3 个平方项 → \(\frac32kT\)。</li>
<li>一维谐振子：动能 + 势能 2 个平方项 → \(kT\)。</li>
<li>双原子分子：平动 3 + 转动 2（高温）→ \(\frac52kT\)，再加振动（若激发）。</li>
</ul>
<p>均分定理只适用于“经典、二次型、温度足够高”的自由度。低温量子自由度会被冻结。</p>

<h3>外场中的经典粒子</h3>
<p>能量 \(\varepsilon=p^2/2m+u(\mathbf r)\)，配分函数分成动量部分和空间部分：</p>
\[
Z_1=\frac{(2\pi mkT)^{3/2}}{h^3}\int e^{-\beta u(\mathbf r)}d^3r.
\]
<p>重力场 \(u=mgz\)、谐振子势 \(u=\frac12m\omega^2x^2\)、线性项 \(ax^2+bx\) 都套这个式子。</p>

''' + checkpoint("7.3", [
    "理想气体 \(Z_1\) 为什么正比于 \(V\)？",
    "三维平动的内能为什么是 \(\frac32NkT\)？",
    "均分定理对哪些自由度不适用？",
    "外场中的配分函数如何分离动量与空间？",
]))

content["SEC_74"] = sec(
    "s74", "7.4", "六张模型卡：第 7 章的应用", "第7章 · 模型",
    r'''
<p class="lead">第 7 章题目看起来多，其实只有六张模型卡。每张卡只记四行：能量、\(Z_1\)、热力学量、极限。</p>

<div class="model-grid">
  <div class="model-card">
    <h4>① 理想气体</h4>
    \[
      Z_1=\frac{V}{h^3}(2\pi mkT)^{3/2}
    \]
    <p>\(U=\frac32NkT\)，\(pV=NkT\)。用于压力、内能、熵。</p>
  </div>
  <div class="model-card">
    <h4>② 二能级系统</h4>
    \[
      Z_1=e^{-\beta\varepsilon_1}+e^{-\beta\varepsilon_2}
    \]
    <p>\(U=N[\varepsilon_1+\Delta/(e^{\beta\Delta}+1)]\)。高温熵 \(Nk\ln2\)。</p>
  </div>
  <div class="model-card">
    <h4>③ 顺磁体</h4>
    \[
      Z_1=\sum_{m=-J}^{J}e^{\beta\mu Bm}
    \]
    <p>小场 \(M\propto B/T\)；强场饱和。\(J=1\) 时 \(Z=1+2\cosh x\)。</p>
  </div>
  <div class="model-card">
    <h4>④ 刚性转子</h4>
    \[
      Z_{\rm rot}=\frac{2IkT}{\hbar^2}
    \]
    <p>高温转动熵 \(S=Nk[\ln(T/\theta_{\rm rot})+1]\)。</p>
  </div>
  <div class="model-card">
    <h4>⑤ 谐振子/固体</h4>
    \[
      Z_1=\frac{1}{1-e^{-\beta\hbar\omega}}
    \]
    <p>平均能量 \(\hbar\omega/(e^{\beta\hbar\omega}-1)\)；低温冻结。</p>
  </div>
  <div class="model-card">
    <h4>⑥ 外场中的经典粒子</h4>
    \[
      Z_1\propto\int e^{-\beta u(\mathbf r)}d^3r
    \]
    <p>重力、线性项、势阱都归到这里。</p>
  </div>
</div>

<h3>二能级系统再看一遍</h3>
\[
U=N\left[\varepsilon_1+\frac{\Delta}{e^{\beta\Delta}+1}\right],
\qquad
S=Nk\left[\ln(1+e^{-\beta\Delta})+\frac{\beta\Delta}{e^{\beta\Delta}+1}\right].
\]
<p>高温：\(U\to N(\varepsilon_1+\varepsilon_2)/2\)，\(S\to Nk\ln2\)。低温：\(U\to N\varepsilon_1\)，\(S\to0\)。</p>

<h3>顺磁体再看一遍</h3>
<p>\(J=1\)，\(x=\mu B/kT\)：</p>
\[
M=n\mu\frac{2\sinh x}{1+2\cosh x}.
\]
<p>\(x\ll1\)：\(M\approx2n\mu^2B/(3kT)\)；\(x\gg1\)：\(M\to n\mu\)。</p>

''' + checkpoint("7.4", [
    "六张模型卡中，哪一张对应光子/声子？",
    "二能级系统的高温熵为什么是 \(Nk\ln2\)？",
    "顺磁体的弱场磁化率为什么正比于 \(1/T\)？",
    "刚性转子的高温配分函数为什么正比于 \(T\)？",
]))

content["SEC_75"] = sec(
    "s75", "7.5", "第 7 章解题模板", "第7章 · 收口",
    r'''
<p class="lead">第 7 章的题，先认模型，再写 \(Z_1\)，最后求导。不要一上来就套公式。</p>

<h3>五步模板</h3>
<ol class="steps">
  <li><div class="step-title">认模型</div><div class="step-body">自由粒子、二能级、顺磁、转子、谐振子、外场？</div></li>
  <li><div class="step-title">写 \(Z_1\)</div><div class="step-body">求和或积分；注意简并度和 \(N!\)。</div></li>
  <li><div class="step-title">求 \(\ln Z_1\)</div><div class="step-body">把乘积分成加法，方便求导。</div></li>
  <li><div class="step-title">求热力学量</div><div class="step-body">\(U=-\partial_\beta\ln Z\)，\(p=(N/\beta)\partial_V\ln Z\)，\(S=(U-F)/T\)。</div></li>
  <li><div class="step-title">检查极限</div><div class="step-body">高温/低温、\(B\to0\)、\(T\to0\)；量纲和符号。</div></li>
</ol>

<h3>一个完整小例子</h3>
<p>二能级系统，求 \(U\) 和 \(S\)：</p>
\[
Z_1=e^{-\beta\varepsilon_1}(1+e^{-\beta\Delta}).
\]
\[
U=-N\partial_\beta\ln Z_1
=N\left[\varepsilon_1+\frac{\Delta}{e^{\beta\Delta}+1}\right].
\]
\[
F=-NkT\ln Z_1
=N\varepsilon_1-NkT\ln(1+e^{-\beta\Delta}),
\]
\[
S=\frac{U-F}{T}
=Nk\left[\ln(1+e^{-\beta\Delta})+\frac{\beta\Delta}{e^{\beta\Delta}+1}\right].
\]
<p>最后检查：\(T\to\infty\) 时 \(S\to Nk\ln2\)，\(T\to0\) 时 \(S\to0\)。</p>

<div class="callout pink">
<b>第 7 章最常见的五个错误：</b>
<ul>
<li>定域系统用了 \(1/N!\)，或气体忘了 \(1/N!\)；</li>
<li>把 \(Z_1\) 和 \(Z\) 混用；</li>
<li>对 \(\beta\) 求导时把 \(\beta\) 当常数；</li>
<li>顺磁体只写两个态，忘了 \(m=0\)；</li>
<li>取极限时没有检查 \(T\to0\) 熵是否为零。</li>
</ul>
</div>

''' + checkpoint("7.5", [
    "第 7 章五步模板的第一步是什么？",
    "定域和非定域系统的 \(Z\) 有什么区别？",
    "二能级系统低温熵为什么趋于零？",
    "顺磁体 \(J=1\) 有几个态？",
]))

content["SEC_81"] = sec(
    "s81", "8.1", "为什么需要巨配分函数", "第8章 · 起点",
    r'''
<p class="lead">第 7 章固定粒子数 \(N\)；第 8 章要处理玻色/费米气体，粒子数会涨落，而且光子数根本不守恒。最方便的工具是<b>巨正则系综</b>：把系统放在“热源 + 粒子源”里，让 \(N\) 和 \(E\) 都能交换。</p>

<h3>从正则到巨正则</h3>
<p>正则配分函数 \(Z_N\) 固定 \(N\)。巨配分函数把所有 \(N\) 的贡献按权重 \(e^{-\alpha N}\) 加起来：</p>
\[
\boxed{
\Xi(\alpha,\beta,V)=\sum_{N=0}^{\infty}e^{-\alpha N}Z_N
}
\]
<p>其中</p>
\[
\alpha=-\frac{\mu}{kT},\qquad \beta=\frac{1}{kT}.
\]
<p>\(\mu\) 是化学势。\(e^{-\alpha}=e^{\mu/kT}\) 叫逸度，控制“加一个粒子”的权重。</p>

<h3>一个非常有用的桥</h3>
<p>对经典近独立气体，\(Z_N=Z_1^N/N!\)，所以</p>
\[
\Xi=\sum_{N=0}^{\infty}\frac{(e^{-\alpha}Z_1)^N}{N!}
=e^{e^{-\alpha}Z_1}.
\]
<p>于是</p>
\[
\ln\Xi=e^{-\alpha}Z_1.
\]
<p>这个式子把第 7 章和第 8 章接起来了：<b>第 7 章的 \(Z_1\) 就是第 8 章巨配分函数的“燃料”</b>。量子情形不能直接这样写，要按能级分别求积（下一节）。</p>

<h3>巨势</h3>
<p>巨配分函数对应的热力学势是巨势：</p>
\[
J=-kT\ln\Xi=-pV.
\]
<p>所以只要求出 \(\ln\Xi\)，压力、内能、粒子数、熵都能得到。</p>

<div class="why"><b>为什么光子可以用巨正则？</b>光子数不守恒，\(\mu=0\)，所以 \(\alpha=0\)。这不是“近似”，而是光子可以被器壁吸收/发射，\(N\) 没有固定值。</div>

''' + checkpoint("8.1", [
    "巨配分函数和正则配分函数最重要的区别是什么？",
    "\(\alpha\) 和 \(\mu\) 的符号关系是什么？",
    "经典理想气体的 \(\ln\Xi\) 为什么等于 \(e^{-\alpha}Z_1\)？",
    "光子的 \(\alpha\) 为什么等于 0？",
]))

content["SEC_82"] = sec(
    "s82", "8.2", "玻色/费米巨配分函数：按能级求积", "第8章 · 核心推导",
    r'''
<p class="lead">独立粒子的巨配分函数可以对每个能级分别求和。玻色子和费米子的区别，只在“一个能级能放几个粒子”。</p>

<h3>单能级：先算最简单的情况</h3>
<p>一个能级 \(\varepsilon\)，简并度 \(\omega=1\)。巨配分函数是</p>
\[
\Xi_\varepsilon=\sum_{n}e^{-n(\alpha+\beta\varepsilon)}.
\]
<p><b>玻色子：</b>\(n=0,1,2,\ldots\)，等比级数：</p>
\[
\Xi_\varepsilon^{\rm BE}=\frac{1}{1-e^{-\alpha-\beta\varepsilon}}.
\]
<p><b>费米子：</b>\(n=0,1\)，只有两项：</p>
\[
\Xi_\varepsilon^{\rm FD}=1+e^{-\alpha-\beta\varepsilon}.
\]
<p>如果有 \(\omega_\varepsilon\) 个简并态，每个态独立，所以取 \(\omega_\varepsilon\) 次方：</p>
\[
\Xi_\varepsilon^{\rm BE}=(1-e^{-\alpha-\beta\varepsilon})^{-\omega_\varepsilon},
\qquad
\Xi_\varepsilon^{\rm FD}=(1+e^{-\alpha-\beta\varepsilon})^{\omega_\varepsilon}.
\]

<h3>整个系统：乘起来</h3>
\[
\boxed{
\ln\Xi_{\rm BE}
=-\sum_l\omega_l\ln\left(1-e^{-\alpha-\beta\varepsilon_l}\right)
}
\]
\[
\boxed{
\ln\Xi_{\rm FD}
=+\sum_l\omega_l\ln\left(1+e^{-\alpha-\beta\varepsilon_l}\right)
}
\]
<p>这两行是第 8 章的总公式。玻色的负号来自 \(-\ln(1-x)\)，费米的正号来自 \(\ln(1+x)\)。</p>

<h3>占据数</h3>
<p>对 \(\ln\Xi\) 关于 \(\alpha\) 求导：</p>
\[
\bar n_l=-\frac{1}{\omega_l}\frac{\partial\ln\Xi}{\partial\alpha}
\]
<p>得到</p>
\[
\boxed{
\bar n_l^{\rm BE}=\frac{1}{e^{\alpha+\beta\varepsilon_l}-1}
}
\]
\[
\boxed{
\bar n_l^{\rm FD}=\frac{1}{e^{\alpha+\beta\varepsilon_l}+1}
}
\]
<p>这与第 6 章的最概然分布完全一致；区别只是现在 \(\alpha\) 由粒子源/化学势给定，而不是由固定 \(N\) 解出。</p>

<div class="callout gold">
<b>只记两行：</b>
\[
\ln\Xi_{\rm BE}=-\sum\omega\ln(1-e^{-\alpha-\beta\varepsilon}),\qquad
\bar n_{\rm BE}=\frac{1}{e^{\alpha+\beta\varepsilon}-1}.
\]
\[
\ln\Xi_{\rm FD}=+\sum\omega\ln(1+e^{-\alpha-\beta\varepsilon}),\qquad
\bar n_{\rm FD}=\frac{1}{e^{\alpha+\beta\varepsilon}+1}.
\]
</div>

''' + checkpoint("8.2", [
    "玻色单能级为什么是等比级数？",
    "费米单能级为什么只有两项？",
    "\(\ln\Xi\) 的求和前面为什么有 \(\omega_l\)？",
    "占据数是对哪个变量求导得到的？",
]))

content["SEC_83"] = sec(
    "s83", "8.3", "从 lnΞ 到热力学量", "第8章 · 公式链",
    r'''
<p class="lead">有了 \(\ln\Xi(\alpha,\beta,V)\)，热力学量全部由偏导给出。和第 7 章一样，关键是“固定什么”。</p>

<h3>五条公式</h3>
\[
\boxed{\bar N=-\frac{\partial\ln\Xi}{\partial\alpha}}
\]
\[
\boxed{U=-\frac{\partial\ln\Xi}{\partial\beta}}
\]
\[
\boxed{p=\frac{1}{\beta}\frac{\partial\ln\Xi}{\partial V}}
\]
\[
\boxed{J=-kT\ln\Xi=-pV}
\]
\[
\boxed{S=k\left(\ln\Xi+\alpha\bar N+\beta U\right)}
\]
<p>如果还有外参量 \(y\)，广义力是</p>
\[
Y=-\frac{1}{\beta}\frac{\partial\ln\Xi}{\partial y}.
\]

<h3>和第 7 章对照</h3>
<div class="table-wrap">
<table>
<thead><tr><th></th><th>正则（第7章）</th><th>巨正则（第8章）</th></tr></thead>
<tbody>
<tr><td>固定</td><td>\(N,T,V\)</td><td>\(\mu,T,V\)（或 \(\alpha,T,V\)）</td></tr>
<tr><td>配分函数</td><td>\(Z\)</td><td>\(\Xi\)</td></tr>
<tr><td>势</td><td>\(F=-kT\ln Z\)</td><td>\(J=-kT\ln\Xi=-pV\)</td></tr>
<tr><td>粒子数</td><td>固定</td><td>\(\bar N=-\partial_\alpha\ln\Xi\)</td></tr>
<tr><td>内能</td><td>\(U=-\partial_\beta\ln Z\)</td><td>\(U=-\partial_\beta\ln\Xi\)</td></tr>
</tbody>
</table>
</div>

<h3>标准流程</h3>
<ol class="steps">
  <li><div class="step-title">写 \(\ln\Xi\)</div><div class="step-body">求和或积分；玻色/费米符号不要错。</div></li>
  <li><div class="step-title">求 \(\bar N\)</div><div class="step-body">用 \(-\partial_\alpha\ln\Xi\)；需要时反解 \(\alpha\) 或 \(\mu\)。</div></li>
  <li><div class="step-title">求 \(U,p\)</div><div class="step-body">分别对 \(\beta,V\) 求导。</div></li>
  <li><div class="step-title">求 \(S,J\)</div><div class="step-body">用 \(S=k(\ln\Xi+\alpha N+\beta U)\)，\(J=-kT\ln\Xi\)。</div></li>
  <li><div class="step-title">取极限</div><div class="step-body">经典 \(e^{-\alpha}\gg1\)；光子 \(\alpha=0\)；电子 \(T\to0\)。</div></li>
</ol>

''' + checkpoint("8.3", [
    "\(\bar N\) 是对 \(\alpha\) 还是 \(\beta\) 求导？",
    "巨势 \(J\) 和 \(pV\) 的关系是什么？",
    "巨正则的熵公式比正则多了哪两项？",
    "为什么说 \(\ln\Xi\) 是特性函数？",
]))

content["SEC_84"] = sec(
    "s84", "8.4", "占据数与经典极限", "第8章 · 从量子到经典",
    r'''
<p class="lead">玻色/费米分布什么时候回到经典？答案是一个无量纲数 \(n\lambda^3\)。它衡量“热德布罗意波长”与粒子间距的关系。</p>

<h3>热波长</h3>
\[
\lambda=\frac{h}{\sqrt{2\pi mkT}}.
\]
<p>如果 \(n\lambda^3\ll1\)，粒子波包几乎不重叠，量子统计关联可以忽略，回到玻尔兹曼统计。相反，\(n\lambda^3\gtrsim1\) 时必须用量子统计。</p>

<h3>弱简并展开</h3>
<p>当 \(e^{-\alpha}\ll1\) 时，把分布展开：</p>
\[
\bar n_l=e^{-\alpha-\beta\varepsilon_l}
\left(1\mp e^{-\alpha-\beta\varepsilon_l}+\cdots\right).
\]
<p>第一项就是玻尔兹曼分布；第二项是量子统计修正。教材给出的一阶修正为</p>
\[
U=\frac32NkT\left[1\pm\frac{1}{4\sqrt2}e^{-\alpha}\right].
\]
<p>其中“+”对应费米子，“−”对应玻色子。物理图像是：费米子排斥（能量偏高），玻色子吸引（能量偏低）。</p>

<figure class="figure">__FIG_FERMI__<figcaption>费米分布：零温是台阶；温度升高后只在 \(\epsilon=\mu\) 附近 \(kT\) 范围内变圆。深层电子几乎不动，只有费米面附近的电子被热激发。</figcaption></figure>

<h3>为什么金属电子热容很小？</h3>
<p>因为 \(T\ll T_F\)，只有费米面附近约 \(kT\) 范围内的电子能吸收热量；绝大多数电子被泡利阻塞。经典均分定理预测每个电子贡献 \(\frac32k\)，与实际严重不符。</p>

''' + checkpoint("8.4", [
    "\(n\lambda^3\ll1\) 的物理意思是什么？",
    "为什么低温金属电子热容远小于经典值？",
    "弱简并展开的第一项对应哪种统计？",
    "费米分布在 \(\epsilon=\mu\) 处等于多少？",
]))

content["SEC_85"] = sec(
    "s85", "8.5", "玻色–爱因斯坦凝聚", "第8章 · 玻色气体",
    r'''
<p class="lead">玻色子在低温下可以大量挤进 \(\varepsilon=0\) 的基态，形成宏观占据——这就是玻色–爱因斯坦凝聚（BEC）。它不是“原子粘在一起”，而是量子统计造成的宏观量子态。</p>

<h3>化学势为什么趋于零</h3>
<p>玻色分布要求</p>
\[
e^{\alpha+\beta\varepsilon}>1
\quad\Longrightarrow\quad
\mu<\varepsilon_0.
\]
<p>取基态能量 \(\varepsilon_0=0\)，则 \(\mu\lt0\)。温度降低时，为保持总粒子数，\(\mu\) 升高，直到 \(\mu\to0^-\)。此时基态占据数发散，宏观粒子开始进入基态。</p>

<h3>临界温度</h3>
<p>由激发态能容纳的粒子数等于总粒子数，得到</p>
\[
n\lambda^3=2.612.
\]
<p>由此</p>
\[
\boxed{
T_c=\frac{2\pi}{(2.612)^{2/3}}\frac{\hbar^2}{mk}n^{2/3}
}
\]
<p>更常用的判据是 \(n\lambda^3\ge2.612\)。</p>

<h3>凝聚体比例</h3>
\[
\boxed{
\frac{N_0}{N}=1-\left(\frac{T}{T_c}\right)^{3/2}
\qquad(T\lt T_c)
}
\]
<p>\(T=0\) 时全部粒子在基态；\(T\to T_c\) 时凝聚体消失。</p>

<figure class="figure">__FIG_BEC__<figcaption>理想玻色气体的凝聚体比例：\(T\lt T_c\) 时宏观粒子数进入 \(\epsilon=0\)；\(T\ge T_c\) 时为零。</figcaption></figure>

<div class="callout pink">
<b>易错：</b>BEC 不是“所有粒子都静止”的经典凝聚，而是宏观数量的粒子占据同一个量子态；粒子之间仍可有相互作用。理想气体只是最简单的模型。
</div>

''' + checkpoint("8.5", [
    "玻色气体的化学势为什么必须小于基态能量？",
    "BEC 的临界条件 \(n\lambda^3=2.612\) 是怎么来的？",
    "\(T\lt T_c\) 时凝聚体比例如何随温度变化？",
    "BEC 和“原子粘在一起”有什么区别？",
]))

content["SEC_86"] = sec(
    "s86", "8.6", "光子气体：Planck 公式", "第8章 · 玻色应用",
    r'''
<p class="lead">光子是玻色子，但光子数不守恒，所以 \(\mu=0,\alpha=0\)。把玻色分布和光子态密度结合，就得到 Planck 公式。</p>

<h3>光子态密度</h3>
<p>光子 \(\varepsilon=\hbar\omega=cp\)，有两个偏振。态密度：</p>
\[
D(\omega)d\omega=\frac{V}{\pi^2c^3}\omega^2d\omega.
\]
<p>平均光子数：</p>
\[
\bar n(\omega)=\frac{1}{e^{\hbar\omega/kT}-1}.
\]
<p>所以能量密度：</p>
\[
\boxed{
U(\omega,T)d\omega
=\frac{V}{\pi^2c^3}
\frac{\hbar\omega^3}{e^{\hbar\omega/kT}-1}d\omega
}
\]
<p>这就是 Planck 谱。</p>

<h3>总能量与压力</h3>
<p>对 \(\omega\) 积分：</p>
\[
U=\frac{\pi^2k^4}{15c^3\hbar^3}VT^4
\quad\Longrightarrow\quad
U\propto VT^4.
\]
<p>辐射压力：</p>
\[
p=\frac{1}{3}\frac{U}{V}.
\]
<p>熵：</p>
\[
S=\frac{4}{3}\frac{U}{T}.
\]
<p>这些结果只靠统计物理和 \(\alpha=0\)，不需要额外假设。</p>

<figure class="figure">__FIG_PLANCK__<figcaption>Planck 谱：不同温度下 \(x^3/(e^x-1)\) 的形状；温度升高，峰值向高频移动，总能量按 \(T^4\) 增长。</figcaption></figure>

''' + checkpoint("8.6", [
    "光子的化学势为什么为零？",
    "光子态密度为什么正比于 \(\omega^2\)？",
    "Planck 公式的低频和高频极限分别回到什么？",
    "为什么光子气体 \(p=U/3V\)？",
]))

content["SEC_87"] = sec(
    "s87", "8.7", "金属中的自由电子气体", "第8章 · 费米应用",
    r'''
<p class="lead">电子是费米子，强简并。零温下电子从最低能级一直填到费米能 \(E_F\)，形成费米球。这个图像解释了金属热容为什么小。</p>

<h3>零温：费米球</h3>
<p>电子数密度 \(n=N/V\)，自旋 \(g=2\)：</p>
\[
n=\frac{2}{(2\pi\hbar)^3}\frac43\pi p_F^3
\quad\Longrightarrow\quad
\boxed{p_F=\hbar(3\pi^2n)^{1/3}}.
\]
<p>费米能：</p>
\[
\boxed{E_F=\frac{p_F^2}{2m}=\frac{\hbar^2}{2m}(3\pi^2n)^{2/3}}.
\]
<p>费米温度 \(T_F=E_F/k\)。对金属，\(T_F\sim10^4\)–\(10^5\) K，远高于室温。</p>

<h3>零温内能与压力</h3>
\[
U(0)=\frac35NE_F.
\]
\[
p(0)=\frac23\frac{U(0)}{V}
=\frac25nE_F.
\]
<p>零温仍有压力，叫简并压；它来自泡利原理，不是热运动。</p>

<h3>有限温度：只有费米面附近活跃</h3>
<p>热激发只影响 \(\epsilon\) 在 \(\mu\) 附近约 \(kT\) 的电子。Sommerfeld 展开给出</p>
\[
C_V\approx\frac{\pi^2}{2}Nk\frac{kT}{E_F}.
\]
<p>所以电子热容正比于 \(T\)，远小于经典值 \(\frac32Nk\)。</p>

''' + checkpoint("8.7", [
    "费米动量 \(p_F\) 为什么正比于 \(n^{1/3}\)？",
    "零温电子气体为什么仍有压力？",
    "为什么金属电子热容正比于 \(T\)，而不是常数？",
    "费米温度高说明什么？",
]))

content["SEC_88"] = sec(
    "s88", "8.8", "第 8 章解题模板", "第8章 · 收口",
    r'''
<p class="lead">第 8 章的题基本分四类：巨配分函数、弱简并、玻色气体（光子/BEC）、费米气体。套模板即可。</p>

<h3>五步模板</h3>
<ol class="steps">
  <li><div class="step-title">判断统计</div><div class="step-body">玻色、费米、还是经典极限？光子 \(\alpha=0\)，电子 \(g=2\)。</div></li>
  <li><div class="step-title">写 \(\ln\Xi\)</div><div class="step-body">求和或积分；注意 \(\omega_l\) 或 \(D(\varepsilon)\)。</div></li>
  <li><div class="step-title">求 \(\bar N\)</div><div class="step-body">\(-\partial_\alpha\ln\Xi\)；需要时解出 \(\mu\)。</div></li>
  <li><div class="step-title">求 \(U,p,S\)</div><div class="step-body">对 \(\beta,V\) 求导；用 \(S=k(\ln\Xi+\alpha N+\beta U)\)。</div></li>
  <li><div class="step-title">取极限/化简</div><div class="step-body">高温经典、低温简并、\(\alpha=0\)、\(T\to0\)。</div></li>
</ol>

<h3>一张判断表</h3>
<div class="table-wrap">
<table>
<thead><tr><th>题目特征</th><th>用什么</th><th>关键公式</th></tr></thead>
<tbody>
<tr><td>“巨配分函数”“粒子数可变”</td><td>巨正则</td><td>\(\ln\Xi\)，\(\bar N=-\partial_\alpha\ln\Xi\)</td></tr>
<tr><td>“光子”“黑体辐射”</td><td>玻色，\(\alpha=0\)</td><td>Planck 谱，\(U\propto T^4\)，\(p=U/3V\)</td></tr>
<tr><td>“金属电子”“费米能”</td><td>费米，\(T\ll T_F\)</td><td>\(p_F=\hbar(3\pi^2n)^{1/3}\)，\(U=3NE_F/5\)</td></tr>
<tr><td>“玻色凝聚”“临界温度”</td><td>玻色，\(\mu\to0\)</td><td>\(n\lambda^3=2.612\)，\(N_0/N=1-(T/T_c)^{3/2}\)</td></tr>
<tr><td>“高温稀薄气体”</td><td>经典极限</td><td>\(e^{-\alpha}\gg1\)，回到玻尔兹曼</td></tr>
</tbody>
</table>
</div>

<div class="callout pink">
<b>第 8 章最常见的六个错误：</b>
<ul>
<li>把 \(\ln\Xi\) 的玻色/费米符号写反；</li>
<li>求 \(\bar N\) 时对 \(\beta\) 而不是 \(\alpha\) 求导；</li>
<li>光子忘记 \(\alpha=0\)；</li>
<li>电子态密度漏掉自旋 \(g=2\)；</li>
<li>把 \(T_F\) 当成“相变温度”；</li>
<li>把 BEC 当成相互作用导致的凝聚。</li>
</ul>
</div>

''' + checkpoint("8.8", [
    "看到“巨配分函数”先写什么？",
    "光子、电子、BEC 各自的特殊条件是什么？",
    "为什么求 \(\bar N\) 要对 \(\alpha\) 求导？",
    "第 8 章的极限通常有哪三类？",
]))

content["SEC_MAP"] = sec(
    "map-sec", "9", "三章一条线：公式地图", "总复习",
    r'''
<p class="lead">把第 6、7、8 章压缩成一张图：状态数 → 分布 → 配分函数 → 热力学量 → 具体气体。</p>

<div class="formula-map">
  <div><b>第6章</b><span>\(\Omega\)、\(S=k\ln\Omega\)、\(a_l\)、\(D(\varepsilon)\)</span></div>
  <div class="arrow">→</div>
  <div><b>第7章</b><span>\(Z_1\)、\(Z=Z_1^N/N!\)、\(F=-kT\ln Z\)、\(U=-\partial_\beta\ln Z\)</span></div>
  <div class="arrow">→</div>
  <div><b>第8章</b><span>\(\Xi\)、\(\ln\Xi\)、\(\bar N,U,p,S,J\)、玻色/费米气体</span></div>
</div>

<h3>只记这 10 个公式</h3>
<ol class="steps">
  <li><b>\(\Omega=N!\prod \omega_l^{a_l}/a_l!\)</b>：经典计数。</li>
  <li><b>\(a_l=\omega_l e^{-\alpha-\beta\varepsilon_l}\)</b>：玻尔兹曼分布。</li>
  <li><b>\(D(\varepsilon)\propto\sqrt{\varepsilon}\)</b>：三维非相对论态密度。</li>
  <li><b>\(Z_1=\sum\omega e^{-\beta\varepsilon}\)</b>：单粒子配分函数。</li>
  <li><b>\(F=-kT\ln Z\)</b>：正则自由能。</li>
  <li><b>\(U=-\partial_\beta\ln Z\)</b>：内能。</li>
  <li><b>\(\ln\Xi=-\sum\omega\ln(1-e^{-\alpha-\beta\varepsilon})\)</b>：玻色巨配分函数。</li>
  <li><b>\(\ln\Xi=+\sum\omega\ln(1+e^{-\alpha-\beta\varepsilon})\)</b>：费米巨配分函数。</li>
  <li><b>\(\bar N=-\partial_\alpha\ln\Xi,\ U=-\partial_\beta\ln\Xi\)</b>：巨正则派生量。</li>
  <li><b>\(p=U/3V\)</b>：光子/极端相对论气体。</li>
</ol>

<h3>六个模型，一张表</h3>
<div class="table-wrap">
<table>
<thead><tr><th>模型</th><th>\(Z_1\) 或 \(\ln\Xi\)</th><th>代表结果</th></tr></thead>
<tbody>
<tr><td>理想气体</td><td>\(V(2\pi mkT)^{3/2}/h^3\)</td><td>\(U=3NkT/2\)，\(pV=NkT\)</td></tr>
<tr><td>二能级</td><td>\(e^{-\beta\varepsilon_1}(1+e^{-\beta\Delta})\)</td><td>\(S\to Nk\ln2\)（高温）</td></tr>
<tr><td>顺磁体</td><td>\(\sum_m e^{\beta\mu Bm}\)</td><td>弱场 \(M\propto B/T\)</td></tr>
<tr><td>转子</td><td>\(2IkT/\hbar^2\)</td><td>\(S=Nk[\ln(T/\theta)+1]\)</td></tr>
<tr><td>光子气体</td><td>\(\ln\Xi\propto VT^3\)</td><td>\(U\propto VT^4\)，\(p=U/3V\)</td></tr>
<tr><td>电子气体</td><td>费米球</td><td>\(E_F\propto n^{2/3}\)，\(C_V\propto T\)</td></tr>
</tbody>
</table>
</div>

''' + checkpoint("地图", [
    "第 6 章到第 7 章的桥是什么？",
    "第 7 章到第 8 章的桥是什么？",
    "光子气体和电子气体分别用哪种统计？",
    "你能不看书画出“状态数 → 分布 → 配分函数 → 热力学量”吗？",
]))

content["SEC_PLAN"] = sec(
    "plan-sec", "10", "10 天跟课计划", "执行方案",
    r'''
<p class="lead">每天 60–90 分钟，优先当前第 8 章，同时用 20 分钟补第 6/7 章的工具。不要停课重学。</p>

<div class="table-wrap">
<table>
<thead><tr><th>天数</th><th>主任务</th><th>最低完成量</th></tr></thead>
<tbody>
<tr><td>1</td><td>工具箱：斯特林、拉格朗日、态密度</td><td>默写三维 \(D(\varepsilon)\)</td></tr>
<tr><td>2</td><td>第6章：玻尔兹曼分布推导</td><td>白纸推一遍 \(a_l\)</td></tr>
<tr><td>3</td><td>第6章：玻色/费米计数、经典极限</td><td>写出三种分布</td></tr>
<tr><td>4</td><td>第7章：\(Z_1\)、\(F,U,S,p\)</td><td>默写五条公式</td></tr>
<tr><td>5</td><td>第7章：理想气体 + 二能级</td><td>做 2 题</td></tr>
<tr><td>6</td><td>第8章：巨配分函数、\(\ln\Xi\)</td><td>推单能级玻色/费米</td></tr>
<tr><td>7</td><td>第8章：\(N,U,p,S\) 派生量</td><td>做 2 题</td></tr>
<tr><td>8</td><td>第8章：弱简并、BEC、光子</td><td>每类 1 题</td></tr>
<tr><td>9</td><td>第8章：电子气体 + 错题</td><td>2 题 + 错题</td></tr>
<tr><td>10</td><td>综合：题库/往年题</td><td>限时 1 套，整理错题</td></tr>
</tbody>
</table>
</div>

<h3>每天 70 分钟模板</h3>
<ul>
<li><b>10 分钟</b>：默写昨天的主公式。</li>
<li><b>25 分钟</b>：看一节本讲义，只看“图像 + 核心公式”。</li>
<li><b>25 分钟</b>：做 2 道题，先自己写。</li>
<li><b>10 分钟</b>：记错题：模型、卡点、正确公式。</li>
</ul>

<h3>如果只剩 3 天</h3>
<ol>
<li>第 1 天：第 8 章巨配分函数 + 单能级推导 + 五条派生公式。</li>
<li>第 2 天：光子气体 + 电子气体 + 各 1 题。</li>
<li>第 3 天：题库错题 + 第 6/7 章模型卡快速复习。</li>
</ol>

''' + checkpoint("计划", [
    "你每天能不能保证 10 分钟闭卷默写？",
    "当前第 8 章的内容有没有当天复述？",
    "错题有没有写“卡在哪一步”？",
    "第 6/7 章是否只补工具，而不是重读？",
]))

content["SEC_SELFTEST"] = sec(
    "selftest-sec", "11", "自测：10 个问题", "检查理解",
    r'''
<p class="lead">先合上资料回答，再点开答案。答不出来就回到对应小节，不要直接背答案。</p>

<details class="qa"><summary>1. 为什么宏观系统的平衡态可以用最概然分布代替？</summary><div class="qa-body">因为 \(\Omega\) 在平衡分布附近极其尖锐地取极大；偏离它的分布数目相对小到可以忽略。宏观量由最概然分布主导。</div></details>
<details class="qa"><summary>2. 三维非相对论自由粒子的态密度为什么是 \(\sqrt{\varepsilon}\)？</summary><div class="qa-body">\(dN\propto p^2dp\)，而 \(\varepsilon\propto p^2\)，\(dp\propto\varepsilon^{-1/2}d\varepsilon\)，所以 \(p^2dp\propto\varepsilon^{1/2}d\varepsilon\)。</div></details>
<details class="qa"><summary>3. 玻尔兹曼分布里的 \(\alpha\) 和化学势是什么关系？</summary><div class="qa-body">\(\alpha=-\mu/(kT)\)。\(\mu\) 是化学势，控制粒子数增加的自由能代价。</div></details>
<details class="qa"><summary>4. 为什么费米分布每个量子态最多一个粒子？</summary><div class="qa-body">费米子计数只允许 \(a_l=0,1\)，所以 \(\Omega_{\rm FD}\) 中 \(a_l\le\omega_l\)；分布分母 \(e^{\alpha+\beta\varepsilon}+1>1\)，占据数小于 1。</div></details>
<details class="qa"><summary>5. 正则配分函数 \(Z\) 和巨配分函数 \(\Xi\) 的根本区别是什么？</summary><div class="qa-body">\(Z\) 固定粒子数 \(N\)；\(\Xi\) 对所有 \(N\) 求和，用 \(e^{-\alpha N}\) 加权，适合粒子数可变/光子/电子气。</div></details>
<details class="qa"><summary>6. 为什么理想气体 \(Z_1\propto V\) 会给出 \(pV=NkT\)？</summary><div class="qa-body">\(p=(N/\beta)\partial_V\ln Z_1\)。\(\ln Z_1=\ln V+\cdots\)，对 \(V\) 求导得 \(1/V\)，所以 \(p=N/(\beta V)=NkT/V\)。</div></details>
<details class="qa"><summary>7. 金属电子热容为什么远小于经典值？</summary><div class="qa-body">电子是强简并费米气体，只有费米面附近约 \(kT\) 的电子能被热激发；深层电子被泡利阻塞。\(C_V\propto T/T_F\)，远小于 \(\frac32Nk\)。</div></details>
<details class="qa"><summary>8. 光子气体为什么 \(\alpha=0\)？</summary><div class="qa-body">光子数不守恒，器壁可以吸收/发射光子，没有固定 \(N\)，所以化学势 \(\mu=0\)，\(\alpha=-\mu/kT=0\)。</div></details>
<details class="qa"><summary>9. BEC 的临界条件是什么？</summary><div class="qa-body">\(n\lambda^3=2.612\)，其中 \(\lambda=h/\sqrt{2\pi mkT}\)。低于临界温度后，宏观粒子数进入 \(\varepsilon=0\) 基态。</div></details>
<details class="qa"><summary>10. 第 8 章求 \(\bar N,U,p\) 分别对什么求导？</summary><div class="qa-body">\(\bar N=-\partial_\alpha\ln\Xi\)，\(U=-\partial_\beta\ln\Xi\)，\(p=(1/\beta)\partial_V\ln\Xi\)。求导时其他变量固定。</div></details>

''' + checkpoint("自测", [
    "10 题中至少答对 7 题，再进入下一章。",
    "答不出的题，回到对应小节的“为什么”框。",
    "不要用背答案代替推导。",
]))

content["SEC_PITFALLS"] = sec(
    "pitfalls-sec", "12", "常见错误清单", "考前检查",
    r'''
<div class="callout pink">
<ol>
<li><b>\(\Omega\) 和 \(Z\) 混用：</b>\(\Omega\) 是微观状态数；\(Z\) 是配分函数。</li>
<li><b>定域/非定域混用：</b>固体、顺磁离子用 \(Z_1^N\)；稀薄气体用 \(Z_1^N/N!\)。</li>
<li><b>斯特林丢项：</b>\(\ln N!\approx N\ln N-N\)，不要只写 \(N\ln N\)。</li>
<li><b>\(\alpha\) 和 \(\mu\) 符号：</b>\(\alpha=-\mu/kT\)。</li>
<li><b>玻色/费米符号：</b>玻色分母 \(-1\)，费米 \(+1\)。</li>
<li><b>电子漏自旋：</b>电子 \(g=2\)，光子两个偏振 \(g=2\)。</li>
<li><b>光子忘 \(\alpha=0\)：</b>光子数不守恒，\(\mu=0\)。</li>
<li><b>导数固定错变量：</b>\(U\) 对 \(\beta\)，\(p\) 对 \(V\)，\(N\) 对 \(\alpha\)。</li>
<li><b>零温电子气当经典：</b>\(T=0\) 仍有费米能和简并压。</li>
<li><b>BEC 当相互作用：</b>理想玻色气体就有 BEC，是量子统计效应。</li>
<li><b>极限不检查：</b>高温应回到经典，低温熵应趋于零。</li>
<li><b>只背结果：</b>题库一改条件就不会；要记模型和公式链。</li>
</ol>
</div>
''')



def inline_katex(page: str) -> str:
    """Embed KaTeX JS/CSS/fonts so the guide works when the HTML is moved alone."""
    kdir = RENDER / "katex"
    css = (kdir / "katex.min.css").read_text(encoding="utf-8")
    for m in list(re.finditer(r"fonts/([^)]+\.woff2)", css)):
        name = m.group(1)
        f = kdir / "fonts" / name
        if not f.exists():
            continue
        b64 = base64.b64encode(f.read_bytes()).decode("ascii")
        css = css.replace("fonts/" + name, "data:font/woff2;base64," + b64)
    page = page.replace('<link rel="stylesheet" href="katex/katex.min.css">', "<style>" + css + "</style>", 1)
    js = (kdir / "katex.min.js").read_text(encoding="utf-8")
    page = page.replace('<script src="katex/katex.min.js"></script>', "<script>" + js + "</script>", 1)
    auto = (kdir / "contrib" / "auto-render.min.js").read_text(encoding="utf-8")
    page = page.replace('<script src="katex/contrib/auto-render.min.js"></script>', "<script>" + auto + "</script>", 1)
    return page

content["SEC_65B"] = sec(
    "s65b", "6.5+", "三道作业题：把模板真正走一遍", "第6章 · 例题对照",
    r'''
<p class="lead">下面用三道作业题把 6.5 节的模板走一遍。重点不是答案，而是看每一步在题目里对应什么动作。</p>

<h3>例 1：6.1 三维自由粒子的态密度</h3>
<div class="problem"><span class="problem-label">题目</span><p>求体积 \(V\) 内，三维非相对论自由粒子在 \(\varepsilon\to\varepsilon+d\varepsilon\) 范围内的量子态数 \(D(\varepsilon)d\varepsilon\)。</p></div>
<div class="table-wrap">
<table class="example-table">
<thead><tr><th>模板步骤</th><th>在 6.1 里具体做什么</th></tr></thead>
<tbody>
<tr><td>① 写 \(dN=(gV/h^3)d^3p\)</td><td>三维动量空间，取球壳 \(d^3p=4\pi p^2dp\)。</td></tr>
<tr><td>② 换能量变量</td><td>\(\varepsilon=p^2/(2m)\)，\(p=\sqrt{2m\varepsilon}\)，\(dp/d\varepsilon=\sqrt{m/(2\varepsilon)}\)。</td></tr>
<tr><td>③ 检查简并度</td><td>无自旋粒子 \(g=1\)；电子 \(g=2\)。</td></tr>
<tr><td>④ 量纲/极限</td><td>\(D(\varepsilon)d\varepsilon\) 是态数，无量纲；低能按 \(\sqrt{\varepsilon}\) 趋零。</td></tr>
</tbody>
</table>
</div>
<ol class="steps">
  <li><div class="step-title">写球壳</div><div class="step-body">\[dN=g\frac{V}{h^3}4\pi p^2dp.\]</div></li>
  <li><div class="step-title">换能量</div><div class="step-body">\[p^2=2m\varepsilon,\qquad p\,dp=m\,d\varepsilon.\]</div></li>
  <li><div class="step-title">代入化简</div><div class="step-body">\[
    dN=g\frac{V}{h^3}4\pi p^2\frac{dp}{d\varepsilon}d\varepsilon
    =g\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}d\varepsilon.
  \]</div></li>
  <li><div class="step-title">检查</div><div class="step-body">结果是 \(\varepsilon^{1/2}\)；电子加 \(g=2\)，光子用 \(\varepsilon=cp\) 换另一条态密度。</div></li>
</ol>
<div class="result"><span class="result-label">结果</span>\[
  \boxed{D(\varepsilon)d\varepsilon=g\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}d\varepsilon}
\]</div>

<h3>例 2：6.5 两种可分辨粒子的最概然分布</h3>
<div class="problem"><span class="problem-label">题目</span><p>系统含两种近独立、可分辨粒子，粒子数分别为 \(N,N'\)。证明平衡时
\[
a_l=\omega_l e^{-\alpha-\beta\varepsilon_l},\qquad
a'_l=\omega'_l e^{-\alpha'-\beta\varepsilon'_l},
\]
并说明 \(\beta\) 相同、\(\alpha,\alpha'\) 一般不同。</p></div>
<div class="table-wrap">
<table class="example-table">
<thead><tr><th>模板步骤</th><th>在 6.5 里具体做什么</th></tr></thead>
<tbody>
<tr><td>① 写 \(\Omega\)</td><td>两种粒子各自独立计数，乘起来：\(\Omega=\Omega_A\Omega_B\)。</td></tr>
<tr><td>② 对数 + 斯特林</td><td>分别展开 \(N!\)、\(a_l!\)、\(N'!\)、\(a_l'!\)。</td></tr>
<tr><td>③ 约束变分</td><td>\(\sum a_l=N\)、\(\sum a'_l=N'\)、总能量固定。</td></tr>
<tr><td>④ 解出 \(a_l\) 并定乘子</td><td>得到两个分布；共同 \(\beta\)，不同 \(\alpha,\alpha'\)。</td></tr>
</tbody>
</table>
</div>
<ol class="steps">
  <li><div class="step-title">写总微观状态数</div><div class="step-body">\[
    \Omega=N!\prod_l\frac{\omega_l^{a_l}}{a_l!}\cdot
    N'!\prod_l\frac{\omega_l'^{a'_l}}{a'_l!}.
  \]</div></li>
  <li><div class="step-title">取对数</div><div class="step-body">\[
    \ln\Omega=N\ln N-\sum_l a_l\ln\frac{a_l}{\omega_l}
    +N'\ln N'-\sum_l a'_l\ln\frac{a'_l}{\omega'_l}.
  \]</div></li>
  <li><div class="step-title">加三个约束</div><div class="step-body">粒子数分别守恒，总能量守恒：
  \[
    \delta\left(\ln\Omega-\alpha\sum a_l-\alpha'\sum a'_l
    -\beta\sum(a_l\varepsilon_l+a'_l\varepsilon'_l)\right)=0.
  \]</div></li>
  <li><div class="step-title">对 \(a_l,a'_l\) 求导</div><div class="step-body">\[
    -\ln\frac{a_l}{\omega_l}-\alpha-\beta\varepsilon_l=0,\qquad
    -\ln\frac{a'_l}{\omega'_l}-\alpha'-\beta\varepsilon'_l=0.
  \]</div></li>
  <li><div class="step-title">解出并解释乘子</div><div class="step-body">\[
    a_l=\omega_l e^{-\alpha-\beta\varepsilon_l},\qquad
    a'_l=\omega'_l e^{-\alpha'-\beta\varepsilon'_l}.
  \]
  <p>两种粒子交换能量，所以 \(\beta=1/kT\) 相同；粒子数 \(N,N'\) 分别固定，所以 \(\alpha,\alpha'\) 一般不同。</p></div></li>
</ol>
<div class="result"><span class="result-label">结果</span>\[
  \boxed{a_l=\omega_l e^{-\alpha-\beta\varepsilon_l},\quad
  a'_l=\omega'_l e^{-\alpha'-\beta\varepsilon'_l},\quad
  \beta=\frac1{kT}}
\]</div>

<h3>例 3：6.6 玻色/费米情形</h3>
<div class="problem"><span class="problem-label">题目</span><p>承 6.5，如果两种粒子分别是玻色子或费米子，结果如何？</p></div>
<div class="table-wrap">
<table class="example-table">
<thead><tr><th>模板步骤</th><th>玻色/费米里具体做什么</th></tr></thead>
<tbody>
<tr><td>① 写 \(\Omega\)</td><td>把 \(\omega_l^{a_l}/a_l!\) 换成玻色或费米的计数。</td></tr>
<tr><td>② 对数 + 斯特林</td><td>形式多了 \(a_l+\omega_l\)、\(\omega_l-a_l\)。</td></tr>
<tr><td>③ 约束变分</td><td>完全同 6.5：\(\alpha,\alpha',\beta\)。</td></tr>
<tr><td>④ 解出</td><td>分母出现 \(-1\) 或 \(+1\)。</td></tr>
</tbody>
</table>
</div>
<ol class="steps">
  <li><div class="step-title">玻色计数</div><div class="step-body">\[
    \Omega_{\rm BE}=\prod_l\frac{(a_l+\omega_l-1)!}{a_l!(\omega_l-1)!}.
  \]</div></li>
  <li><div class="step-title">费米计数</div><div class="step-body">\[
    \Omega_{\rm FD}=\prod_l\frac{\omega_l!}{a_l!(\omega_l-a_l)!}.
  \]</div></li>
  <li><div class="step-title">同样做约束变分</div><div class="step-body">对 \(\ln\Omega_{\rm BE/FD}\) 重复“取对数、加 \(\alpha,\beta\)、对 \(a_l\) 求导”。</div></li>
  <li><div class="step-title">得到两种分布</div><div class="step-body">\[
    a_l^{\rm BE}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}-1},\qquad
    a_l^{\rm FD}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}+1}.
  \]
  <p>两种粒子各自有 \(\alpha,\alpha'\)，但共享同一个 \(\beta=1/kT\)。经典极限 \(e^{-\alpha}\gg1\) 时，两个分母都近似 \(e^{\alpha+\beta\varepsilon}\)，回到 6.5 的玻尔兹曼结果。</p></div></li>
</ol>
<div class="result"><span class="result-label">结果</span>\[
  \boxed{
  a_l^{\rm BE}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}-1},\qquad
  a_l^{\rm FD}=\frac{\omega_l}{e^{\alpha+\beta\varepsilon_l}+1}
  }
\]</div>

<div class="callout pink">
<b>对照时最该看的三点：</b>
<ul>
<li><b>6.1：</b>模板的“换能量变量”就是 \(p^2dp\to\varepsilon^{1/2}d\varepsilon\)。</li>
<li><b>6.5：</b>为什么 \(\alpha,\alpha'\) 不同、\(\beta\) 相同？粒子数分别守恒、能量可以交换。</li>
<li><b>6.6：</b>只换计数，不换变分框架；玻色分母 \(-1\)，费米分母 \(+1\)。</li>
</ul>
</div>

<p class="lead">如果想把这三题再展开看完整版，可以配合 <a href="thermo_ch6_solutions.html">第六章 6.1–6.6 题解</a> 一起读。</p>
''' + checkpoint("作业题对照", [
    "6.1 的 \(g\) 什么时候取 2？",
    "6.5 为什么两个 \(\alpha\) 不同、\(\beta\) 相同？",
    "6.6 中玻色和费米的分母符号分别是什么？",
    "哪一步是三种统计完全共享的？",
]))


content["SEC_SYMBOLS"] = sec(
    "symbols", "0.0", "符号表：每个字母是什么意思", "速查",
    r'''
<p class="lead">统计物理的公式看起来吓人，很多时候只是字母不熟。先按“微观量 → 统计量 → 宏观量”记，不要孤立背。</p>

<h3>微观状态和粒子</h3>
<div class="table-wrap">
<table class="sym-table">
<thead><tr><th>符号</th><th>含义</th><th>怎么来的</th></tr></thead>
<tbody>
<tr><td>\(l\)</td><td>能级编号</td><td>把单粒子能级排成 \(\varepsilon_1,\varepsilon_2,\ldots\)，\(l\) 只是序号</td></tr>
<tr><td>\(\varepsilon_l\)</td><td>第 \(l\) 个单粒子能级的能量</td><td>单粒子哈密顿量的本征值</td></tr>
<tr><td>\(\omega_l\)</td><td>第 \(l\) 个能级的简并度</td><td>同一能量对应的独立量子态数</td></tr>
<tr><td>\(a_l\)</td><td>第 \(l\) 个能级上的粒子数</td><td>由分布或统计平均得到，不是固定常数</td></tr>
<tr><td>\(g\)</td><td>自旋/内部简并度</td><td>电子 \(g=2\)，光子两个偏振 \(g=2\)，无自旋 \(g=1\)</td></tr>
<tr><td>\(N,N'\)</td><td>两类粒子的总数</td><td>撇号表示“另一类粒子”</td></tr>
<tr><td>\(a'_l,\omega'_l,\varepsilon'_l\)</td><td>第二类粒子的对应量</td><td>同上，只是换了粒子种类</td></tr>
</tbody>
</table>
</div>
<div class="callout gold"><b>别混：</b>\(\omega_l\) 是小写 omega，表示一个能级的简并度；\(\Omega\) 是大写 Omega，表示整个系统的微观状态数。</div>

<h3>统计量</h3>
<div class="table-wrap">
<table class="sym-table">
<thead><tr><th>符号</th><th>含义</th><th>怎么来的</th></tr></thead>
<tbody>
<tr><td>\(\Omega\)</td><td>微观状态数</td><td>数排列组合得到；\(S=k\ln\Omega\)</td></tr>
<tr><td>\(Z_1\)</td><td>单粒子配分函数</td><td>\(Z_1=\sum_l\omega_l e^{-\beta\varepsilon_l}\)，是玻尔兹曼权重之和</td></tr>
<tr><td>\(Z\)（或 \(Z_N\)）</td><td>\(N\) 粒子正则配分函数</td><td>对整个系统求和；近独立时 \(Z=Z_1^N\) 或 \(Z_1^N/N!\)</td></tr>
<tr><td>\(\Xi\)</td><td>巨配分函数</td><td>粒子数可变：\(\Xi=\sum_N e^{-\alpha N}Z_N\)</td></tr>
<tr><td>\(\alpha\)</td><td>粒子数约束的拉格朗日乘子</td><td>由 \(\sum a_l=N\) 引入；物理上 \(\alpha=-\mu/(kT)\)</td></tr>
<tr><td>\(\beta\)</td><td>逆温度</td><td>由能量约束引入；与热力学比较得 \(\beta=1/(kT)\)</td></tr>
<tr><td>\(\mu\)</td><td>化学势</td><td>增加一个粒子所需的自由能代价；\(\mu=-kT\alpha\)</td></tr>
<tr><td>\(h\)</td><td>普朗克常量</td><td>\(h=6.626\times10^{-34}\ \mathrm{J\cdot s}\)；相空间每个量子态占 \(h^3\)，热波长 \(\lambda=h/\sqrt{2\pi mkT}\) 也用它</td></tr>
<tr><td>\(\hbar\)</td><td>约化普朗克常量</td><td>\(\hbar=h/(2\pi)=1.055\times10^{-34}\ \mathrm{J\cdot s}\)；角频率 \(\omega\) 的能量用 \(\hbar\omega\)</td></tr>
<tr><td>\(k\)</td><td>玻尔兹曼常量</td><td>实验常数，把温度换算成能量</td></tr>
<tr><td>\(T\)</td><td>绝对温度</td><td>热力学温度</td></tr>
</tbody>
</table>
</div>

<h3>宏观热力学量</h3>
<div class="table-wrap">
<table class="sym-table">
<thead><tr><th>符号</th><th>含义</th><th>来源</th></tr></thead>
<tbody>
<tr><td>\(U\)</td><td>内能</td><td>\(U=\sum_l a_l\varepsilon_l\)，能量的统计平均</td></tr>
<tr><td>\(S\)</td><td>熵</td><td>\(S=k\ln\Omega\)，或由 \(F,U,T\) 关系得到</td></tr>
<tr><td>\(F\)</td><td>亥姆霍兹自由能</td><td>\(F=U-TS\)；正则系综 \(F=-kT\ln Z\)</td></tr>
<tr><td>\(J\)</td><td>巨势</td><td>巨正则系综 \(J=-kT\ln\Xi=-pV\)</td></tr>
<tr><td>\(p\)</td><td>压强</td><td>\(p=-(∂F/∂V)_T\) 或 \(p=(1/β)∂_V\ln\Xi\)</td></tr>
<tr><td>\(V\)</td><td>体积</td><td>系统给定</td></tr>
<tr><td>\(H\)</td><td>焓（热力学）；也常表示哈密顿量</td><td>热力学 \(H=U+pV\)；量子力学 \(H\psi=E\psi\)</td></tr>
<tr><td>\(G\)</td><td>吉布斯函数</td><td>\(G=F+pV\)</td></tr>
</tbody>
</table>
</div>

<div class="callout gold"><b>\(h\)、\(\hbar\)、\(H\) 不是一回事：</b>\(h\) 是普朗克常量；\(\hbar=h/(2\pi)\) 是约化普朗克常量；\(H\) 在热力学中是焓，在量子力学中是哈密顿量。看到 \(\hbar\omega\) 时不要把它当成 \(h\omega\)。</div>

<h3>数学记号</h3>
<div class="table-wrap">
<table class="sym-table">
<thead><tr><th>记号</th><th>含义</th></tr></thead>
<tbody>
<tr><td>\(\sum_l\)</td><td>对所有能级 \(l\) 求和</td></tr>
<tr><td>\(\prod_l\)</td><td>对所有能级 \(l\) 连乘</td></tr>
<tr><td>\(\delta\)</td><td>变分：让某个量取极值的小变化</td></tr>
<tr><td>\(\partial\)</td><td>偏导数</td></tr>
<tr><td>\(\propto\)</td><td>正比于</td></tr>
<tr><td>\(\ll,\gg\)</td><td>远小于、远大于</td></tr>
<tr><td>\('\)</td><td>撇号：另一类粒子或另一个变量</td></tr>
</tbody>
</table>
</div>

<h3>把两个核心公式读成人话</h3>
\[
a_l=\omega_l e^{-\alpha-\beta\varepsilon_l}
\]
<p>读作：第 \(l\) 个能级上的粒子数 = 该能级的量子态数 × 玻尔兹曼权重 × 总粒子数因子。</p>
\[
N=e^{-\alpha}Z_1
\]
<p>读作：总粒子数 = 粒子数因子 × 单粒子配分函数。</p>

<h3>为什么 \(\beta=1/(kT)\)、\(\alpha=-\mu/(kT)\)？</h3>
<p>\(\alpha,\beta\) 一开始只是拉格朗日乘子，用来固定 \(N,U\)。把统计结果与热力学关系</p>
\[
dS=\frac1T dU+\frac pT dV-\frac{\mu}{T}dN
\]
<p>对比，就能确定 \(\beta=1/(kT)\)、\(\alpha=-\mu/(kT)\)。所以它们不是随便定义的常数，而是与温度、化学势对接后的参数。</p>

<h3>最容易混的四对</h3>
<ul>
<li><b>\(a_l\) vs \(\alpha\)：</b>前者是第 \(l\) 个能级的粒子数，后者是粒子数约束的乘子。</li>
<li><b>\(\omega_l\) vs \(\Omega\)：</b>前者是一个能级的简并度，后者是整个系统的微观状态数。</li>
<li><b>\(Z_1\) vs \(Z\)：</b>前者是单粒子配分函数，后者是 \(N\) 粒子系统配分函数。</li>
<li><b>\(\varepsilon_l\) vs \(E\) vs \(U\)：</b>\(\varepsilon_l\) 是单粒子能级，\(E\) 是系统总能量，\(U\) 是内能（统计平均）。</li>
</ul>
''' + checkpoint("符号表", [
    r"\(a_l\) 和 \(\alpha\) 有什么区别？",
    r"\(\omega_l\) 和 \(\Omega\) 分别是什么？",
    r"\(\beta\) 和 \(T\) 是什么关系？",
    r"\(Z_1\)、\(Z\)、\(\Xi\) 各用于什么场景？",
]))


# ---------------------------------------------------------------- fill placeholders
content["FIG_DOS"] = fig_dos
content["FIG_FERMI"] = fig_fermi
content["FIG_PLANCK"] = fig_planck
content["FIG_BEC"] = fig_bec

for key, val in parts.items():
    content["PART_" + key] = val

# The svg helper already returns a <figure> element; remove the outer wrapper used in the prose.
body = re.sub(r'<figure class="figure">(__FIG_[A-Z]+__)<figcaption>.*?</figcaption></figure>', r'\1', body, flags=re.S)

for key, val in content.items():
    body = body.replace(f"__{key}__", val)

left = [k for k in ["PART_TOOLKIT", "PART_CH6", "PART_CH7", "PART_CH8", "PART_MAP", "SEC_TOOLKIT", "SEC_61", "SEC_62", "SEC_63", "SEC_64", "SEC_65", "SEC_71", "SEC_72", "SEC_73", "SEC_74", "SEC_75", "SEC_81", "SEC_82", "SEC_83", "SEC_84", "SEC_85", "SEC_86", "SEC_87", "SEC_88", "SEC_MAP", "SEC_PLAN", "SEC_SELFTEST", "SEC_PITFALLS"] if f"__{k}__" in body]
print("unreplaced", left)

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]

prefix = re.sub(r"<title>.*?</title>", "<title>统计物理 6–8 章 · 一步一步学</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="热力学统计物理第6–8章学习指南：微观状态数、玻尔兹曼/玻色/费米分布、配分函数、巨配分函数、光子气体与电子气体。">',
    prefix, count=1, flags=re.S,
)

extra_css = r"""
  /* ---------- study guide ---------- */
  .roadmap { display:flex; flex-direction:column; gap:6px; margin:10px 0 8px; }
  .roadmap div { display:flex; gap:9px; align-items:flex-start; padding:7px 10px; background:var(--teal-soft); border-left:3px solid var(--teal); border-radius:0 7px 7px 0; }
  .roadmap b { min-width:62px; color:var(--teal); }
  .roadmap span { color:var(--ink-2); font-size:.92em; }

  .part-head { margin:30px 0 12px; padding:18px 22px; border-radius:16px; background:linear-gradient(135deg,#eef9f5,#fbfdfc); border:1px solid var(--line); }
  .part-head .eyebrow { margin-bottom:3px; }
  .part-head h2 { margin:0 0 4px; font-size:1.28rem; color:var(--teal); }
  .part-head p:last-child { margin:0; color:var(--muted); font-size:.92rem; }

  .guide-sec { background:var(--paper); border:1px solid var(--line); border-radius:15px; margin:12px 0; box-shadow:var(--shadow-soft); overflow:hidden; }
  .guide-head { display:flex; align-items:center; gap:10px; padding:15px 20px; border-bottom:1px solid var(--line); background:linear-gradient(90deg,var(--teal-soft),transparent 72%); }
  .gnum { flex:0 0 auto; min-width:46px; height:32px; border-radius:9px; background:var(--teal); color:#fff; font-weight:700; display:flex; align-items:center; justify-content:center; font-size:.84rem; letter-spacing:.03em; }
  .guide-head h2 { margin:0; font-size:1.08rem; }
  .gtag { margin-left:auto; flex:0 0 auto; font-size:.71rem; color:var(--teal); background:var(--teal-soft); border:1px solid #cdebe3; border-radius:999px; padding:3px 9px; }
  .guide-body { padding:14px 20px 18px; }
  .guide-body h3 { font-size:.98rem; margin:16px 0 6px; color:var(--teal); display:flex; align-items:center; gap:6px; }
  .guide-body h3::before { content:'◆'; font-size:.62em; color:var(--teal); opacity:.55; }
  .guide-body p { font-size:.94rem; }
  .guide-body .lead { margin:0 0 8px; color:var(--ink-2); }

  .why { margin:10px 0 12px; padding:9px 12px; background:#f8f4ff; border-left:3px solid var(--indigo); border-radius:0 7px 7px 0; font-size:.9rem; color:var(--ink-2); }
  .why b { color:var(--indigo); }

  .checkpoint { margin:16px 0 2px; padding:12px 14px; background:var(--gold-soft); border:1px solid #ecd9a8; border-radius:10px; font-size:.9rem; }
  .checkpoint > b { color:var(--gold); display:block; margin-bottom:3px; }
  .checkpoint ol { margin:4px 0 0 20px; }

  .model-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:10px 0 6px; }
  .model-card { padding:12px; border:1px solid var(--line); border-radius:10px; background:var(--paper-soft); }
  .model-card h4 { margin:0 0 4px; font-size:.9rem; color:var(--teal); }
  .model-card p { margin:4px 0 0; font-size:.82rem; color:var(--muted); }
  .model-card .katex-display { margin:.35em 0; }

  .formula-map { display:flex; align-items:stretch; gap:8px; margin:12px 0; }
  .formula-map > div:not(.arrow) { flex:1; padding:12px; border:1px solid var(--line); border-radius:10px; background:var(--paper-soft); }
  .formula-map b { display:block; color:var(--teal); font-size:.95rem; margin-bottom:4px; }
  .formula-map span { color:var(--ink-2); font-size:.84rem; }
  .formula-map .arrow { flex:0 0 auto; display:flex; align-items:center; color:var(--teal); font-size:1.3rem; }

  .figure { margin:14px 0 16px; padding:10px 10px 6px; background:#fbfdfc; border:1px solid var(--line); border-radius:12px; }
  .figure svg { display:block; width:100%; height:auto; }
  .figure figcaption { margin-top:6px; padding:0 4px; color:var(--muted); font-size:.8rem; line-height:1.65; }

  .qa { border:1px solid var(--line); border-radius:9px; margin:7px 0; background:var(--paper-soft); padding:0 14px; }
  .qa > summary { cursor:pointer; padding:10px 2px; font-weight:600; font-size:.92rem; }
  .qa > summary::-webkit-details-marker { display:none; }
  .qa > summary::before { content:'▸'; color:var(--teal); margin-right:7px; }
  .qa[open] > summary::before { content:'▾'; }
  .qa .qa-body { padding:2px 2px 12px; font-size:.9rem; color:var(--ink-2); border-top:1px dashed var(--line); }

  .example-table td:first-child { color:var(--teal); font-weight:600; white-space:nowrap; }
  .example-table td { font-size:.83rem; }

  .sym-table td:first-child { color:var(--teal); font-weight:700; white-space:nowrap; }
  .sym-table td { font-size:.84rem; }

  @media (max-width:760px) {
    .model-grid { grid-template-columns:1fr; }
    .formula-map { flex-direction:column; }
    .formula-map .arrow { justify-content:center; transform:rotate(90deg); }
    .guide-head { flex-wrap:wrap; }
    .gtag { margin-left:0; }
  }
"""
prefix = prefix.replace("</style>", extra_css + "</style>", 1)

out = prefix + body + "\n" + suffix
out = inline_katex(out)
# Python interpreted \alpha etc. in a few non-raw checkpoint strings; restore them.
out = out.replace("\x07", "\\a").replace("\x08", "\\b").replace("\x0b", "\\v").replace("\x0c", "\\f")
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out), "chars")

