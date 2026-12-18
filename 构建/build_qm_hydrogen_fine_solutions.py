# -*- coding: utf-8 -*-
"""Build the hydrogen fine/hyperfine structure homework solutions page."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_hydrogen_fine_solutions.html"


def inline_katex(page: str) -> str:
    kdir = RENDER / "katex"
    css = (kdir / "katex.min.css").read_text(encoding="utf-8")
    for m in list(re.finditer(r"fonts/([^)]+\.woff2)", css)):
        name = m.group(1)
        f = kdir / "fonts" / name
        if not f.exists():
            continue
        css = css.replace("fonts/" + name, "data:font/woff2;base64," + base64.b64encode(f.read_bytes()).decode("ascii"))
    page = page.replace('<link rel="stylesheet" href="katex/katex.min.css">', "<style>" + css + "</style>", 1)
    page = page.replace('<script src="katex/katex.min.js"></script>', "<script>" + (kdir / "katex.min.js").read_text(encoding="utf-8") + "</script>", 1)
    page = page.replace('<script src="katex/contrib/auto-render.min.js"></script>', "<script>" + (kdir / "contrib" / "auto-render.min.js").read_text(encoding="utf-8") + "</script>", 1)
    return page


BASIS = {
 "1": r"氢原子中质子的库仑电场、电子静止系中的磁场变换 \(\mathbf B=-\mathbf v_e\times\mathbf E/c^2\)、轨道角动量 \(\mathbf L=m\mathbf r\times\mathbf v_e\)；典型尺度取 \(r=a_0\)、\(L\sim\hbar\)。",
 "2": r"玻尔能级公式 \(E_n=-me^4/[2(4\pi\epsilon_0)^2\hbar^2n^2]\)；精细结构常数定义 \(\alpha=e^2/(4\pi\epsilon_0\hbar c)\)。",
 "3": r"角动量对易关系 \([L_i,L_j]=i\hbar\epsilon_{ijk}L_k\)、\([S_i,S_j]=i\hbar\epsilon_{ijk}S_k\)、轨道与自旋自由度对易 \([L_i,S_j]=0\)；\(\mathbf J=\mathbf L+\mathbf S\)。",
}

FLOW = {
 "1": [
  ("①", r"写出质子在电子处产生的电场。", r"库仑场 \(E=e/(4\pi\epsilon_0r^2)\)"),
  ("②", r"换到电子静止系，求质子运动产生的磁场。", r"低速磁场变换 \(B=vE/c^2\)"),
  ("③", r"用 \(L=mrv\) 消去 \(v\)。", r"轨道角动量定义"),
  ("④", r"取 \(r=a_0,L=\hbar\)，估算典型场强。", r"氢原子尺度；\(a_0=5.29\times10^{-11}\) m"),
  ("⑤", r"核对数量级和物理含义。", r"12.5 T；基态 \(L=0\) 时此场为零"),
 ],
 "2": [
  ("①", r"写出氢原子能级的玻尔公式。", r"库仑势 + 玻尔模型/薛定谔方程"),
  ("②", r"定义精细结构常数 \(\alpha\)。", r"\(\alpha=e^2/(4\pi\epsilon_0\hbar c)\)"),
  ("③", r"把 \(e^2/(4\pi\epsilon_0)\) 换成 \(\alpha\hbar c\)。", r"代数代换"),
  ("④", r"化简并与 \(E_n=-mc^2\alpha^2/(2n^2)\) 比较。", r"静止能 \(mc^2\) 引入"),
 ],
 "3": [
  ("①", r"列出 \(L,L\)、\(S,S\)、\(L,S\) 的基本对易关系。", r"角动量代数；不同自由度独立"),
  ("②", r"计算 \([L\cdot S,L_i]\)。", r"\(\sum_jS_j[L_j,L_i]\)；Levi-Civita"),
  ("③", r"计算 \([L\cdot S,S_i]\)。", r"\(\sum_jL_j[S_j,S_i]\)"),
  ("④", r"利用 \(J=L+S\) 求 \([L\cdot S,J]\)。", r"对易子线性；前两问相加"),
  ("⑤", r"利用 \(L^2,S^2\) 是标量求 d、e。", r"标量与矢量算符对易"),
  ("⑥", r"用 \(J^2=L^2+S^2+2L\cdot S\) 求 f。", r"\(J^2\) 展开"),
 ],
}

def card(num, title, tag, problem, idea, steps, result, pitfall):
    step_html = "".join(
        f'<li><div class="step-title">{t}</div><div class="step-body">{b}</div></li>'
        for t, b in steps
    )
    basis = BASIS.get(num, "")
    flow = FLOW.get(num, [])
    basis_html = f'<div class="basisbox"><b>本题依据：</b>{basis}</div>' if basis else ""
    flow_html = ""
    if flow:
        rows = "".join(
            f'<tr><td class="fs">{a}</td><td>{b}</td><td class="src">{c}</td></tr>'
            for a, b, c in flow
        )
        flow_html = f'''<div class="flow">
  <div class="flow-h">作答流程与依据</div>
  <div class="flow-wrap"><table>
    <thead><tr><th>步骤</th><th>做什么</th><th>依据 / 来源</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</div>'''
    return f'''
<article class="qcard" id="q{num}">
  <div class="qhead">
    <div class="qnum">{num}</div>
    <h2>{title}</h2>
    <span class="tag">{tag}</span>
  </div>
  <div class="qbody">
    <div class="problem"><span class="problem-label">题目</span>{problem}</div>
    {basis_html}
    <div class="callout gold"><b>思路：</b>{idea}</div>
    {flow_html}
    <ol class="steps">{step_html}</ol>
    <div class="result"><span class="result-label">结论</span>{result}</div>
    <div class="callout pink"><b>易错点：</b>{pitfall}</div>
  </div>
</article>
'''


cards = {}

cards["1"] = card(
    "1", "氢原子内的有效磁场估算", "判断题",
    r'''<p>已知质子（运动产生的）磁场：</p>
    \[
      \mathbf B=\frac{1}{4\pi\epsilon_0}\frac{e}{mc^2r^3}\mathbf L.
    \]
    <p>则氢原子内磁场大小约为 \(B\approx12\,\mathrm T\)。判断对错。</p>''',
    r'''先承认题给公式的来源：它不是质子的内禀磁矩，而是质子的库仑场在电子静止系中变换出来的磁场。再用氢原子典型尺度 \(r=a_0\)、轨道角动量 \(L\sim\hbar\) 估算。''',
    [
        ("质子的库仑场", r'''<p>质子（近似静止）在距 \(r\) 处产生</p>
        \[
          \mathbf E=\frac{1}{4\pi\epsilon_0}\frac{e}{r^2}\hat{\mathbf r}.
        \]</p>'''),
        ("换到电子静止系", r'''<p>电子以速度 \(\mathbf v_e\) 绕质子运动。在电子瞬时静止系中，质子以 \(-\mathbf v_e\) 运动，产生磁场</p>
        \[
          \mathbf B=\frac{1}{c^2}(-\mathbf v_e)\times\mathbf E.
        \]</p>
        <p>取大小：</p>
        \[
          B=\frac{1}{4\pi\epsilon_0}\frac{ev_e}{c^2r^2}.
        \]</p>'''),
        ("用角动量消去速度", r'''<p>轨道角动量大小 \(L=mrv_e\)，所以 \(v_e=L/(mr)\)：</p>
        \[
          B=\frac{1}{4\pi\epsilon_0}\frac{eL}{mc^2r^3}.
        \]</p>
        <p>这正是题给的关系。</p>'''),
        ("取氢原子典型尺度", r'''<p>取 \(r=a_0=5.29\times10^{-11}\,\mathrm m\)、\(L\sim\hbar\)：</p>
        \[
          B\sim
          \frac{1}{4\pi\epsilon_0}
          \frac{e\hbar}{mc^2a_0^3}
          \approx12.5\,\mathrm T.
        \]</p>'''),
        ("物理含义检查", r'''<p>这给出的是 \(10^1\,\mathrm T\) 量级的自旋–轨道有效磁场，所以题中 \(B\approx12\,\mathrm T\) 的数量级判断是对的。</p>
        <p>但要注意：氢原子基态 \(L=0\)，这个轨道运动产生的磁场为零；这里是取 \(L\sim\hbar\) 的典型尺度。质子的内禀磁矩在电子处产生的场只有约 \(10^{-2}\,\mathrm T\) 的量级，不是这个 12 T。</p>'''),
    ],
    r'''<p>数量级判断：<b>对</b>。</p>
    \[
      \boxed{B\sim\frac{1}{4\pi\epsilon_0}\frac{e\hbar}{mc^2a_0^3}\approx12.5\,\mathrm T}
    \]
    <p>这是自旋–轨道有效磁场的典型尺度；基态 \(L=0\) 时该场为零。</p>''',
    r'''<p>不要把题给场误认为质子内禀磁矩的场；题目公式是相对运动产生的磁场。也不要在基态 \(L=0\) 时硬说存在 12 T 的轨道场——12 T 是取 \(L\sim\hbar\) 的典型量级。</p>''',
)

cards["2"] = card(
    "2", "用精细结构常数表示玻尔能量", "判断题",
    r'''<p>用精细结构常数和静止能 \(mc^2\) 表示玻尔能量：</p>
    \[
      E_n=-\frac{mc^2\alpha^2}{2n^2}.
    \]
    <p>判断对错。</p>''',
    r'''从氢原子玻尔能级公式出发，把 \(e^2/(4\pi\epsilon_0)\) 用 \(\alpha\hbar c\) 代换即可。''',
    [
        ("玻尔能级公式", r'''<p>\[
          E_n=-\frac{me^4}
          {2(4\pi\epsilon_0)^2\hbar^2n^2}.
        \]</p>'''),
        ("定义精细结构常数", r'''<p>\[
          \alpha=\frac{e^2}{4\pi\epsilon_0\hbar c}
          \approx\frac1{137.036}.
        \]</p>
        <p>所以</p>
        \[
          \frac{e^2}{4\pi\epsilon_0}=\alpha\hbar c.
        \]'''),
        ("代入", r'''<p>\[
          E_n=-\frac{m(\alpha\hbar c)^2}
          {2\hbar^2n^2}
          =-\frac{mc^2\alpha^2}{2n^2}.
        \]</p>'''),
        ("数值检查", r'''<p>\[
          \frac{mc^2\alpha^2}{2}
          \approx13.6\,\mathrm{eV}.
        \]</p>
        <p>因此 \(E_n=-13.6\,\mathrm{eV}/n^2\)，和原来的结果一致。</p>'''),
    ],
    r'''<p><b>对</b>。</p>
    \[
      \boxed{E_n=-\frac{mc^2\alpha^2}{2n^2}}
    \]
    <p>其中 \(\alpha=e^2/(4\pi\epsilon_0\hbar c)\approx1/137\)，\(mc^2\) 是电子静止能量。</p>''',
    r'''<p>不要漏掉平方：\(\alpha\) 是 \(e^2/(4\pi\epsilon_0\hbar c)\)，代入 \(e^4\) 时变成 \(\alpha^2\)。也不要把 \(mc^2\) 写成 \(mc\)。</p>''',
)

cards["3"] = card(
    "3", "计算 \(L\cdot S\) 的六个对易式", "计算题",
    r'''<p>计算下面的对易式：</p>
    <p>a. \([\,\mathbf L\cdot\mathbf S,\mathbf L\,]\)</p>
    <p>b. \([\,\mathbf L\cdot\mathbf S,\mathbf S\,]\)</p>
    <p>c. \([\,\mathbf L\cdot\mathbf S,\mathbf J\,]\)</p>
    <p>d. \([\,\mathbf L\cdot\mathbf S,L^2\,]\)</p>
    <p>e. \([\,\mathbf L\cdot\mathbf S,S^2\,]\)</p>
    <p>f. \([\,\mathbf L\cdot\mathbf S,J^2\,]\)</p>''',
    r'''先把 \(L\cdot S\) 写成 \(\sum_iL_iS_i\)，用角动量对易关系和对不同自由度的 \([L_i,S_j]=0\)；最后用 \(J=L+S\)、\(J^2=L^2+S^2+2L\cdot S\)。''',
    [
        ("基本对易关系", r'''<p>\[
          [L_i,L_j]=i\hbar\epsilon_{ijk}L_k,
          \qquad
          [S_i,S_j]=i\hbar\epsilon_{ijk}S_k,
          \qquad
          [L_i,S_j]=0.
        \]</p>
        <p>且</p>
        \[
          \mathbf L\cdot\mathbf S=L_xS_x+L_yS_y+L_zS_z.
        \]'''),
        ("a. 与 \(L_i\) 对易", r'''<p>\[
          [\mathbf L\cdot\mathbf S,L_i]
          =\sum_j S_j[L_j,L_i]
          =i\hbar\sum_{j,k}\epsilon_{jik}S_jL_k.
        \]</p>
        <p>因为 \(S_jL_k=L_kS_j\)，把 Levi-Civita 指标整理后得到</p>
        \[
          \boxed{[\mathbf L\cdot\mathbf S,\mathbf L]
          =i\hbar(\mathbf L\times\mathbf S)}.
        \]</p>'''),
        ("b. 与 \(S_i\) 对易", r'''<p>同理</p>
        \[
          [\mathbf L\cdot\mathbf S,S_i]
          =\sum_j L_j[S_j,S_i]
          =i\hbar(\mathbf S\times\mathbf L)_i.
        \]</p>
        <p>因此</p>
        \[
          \boxed{[\mathbf L\cdot\mathbf S,\mathbf S]
          =i\hbar(\mathbf S\times\mathbf L)
          =-i\hbar(\mathbf L\times\mathbf S)}.
        \]</p>'''),
        ("c. 与 \(J\) 对易", r'''<p>因为 \(\mathbf J=\mathbf L+\mathbf S\)：</p>
        \[
          [\mathbf L\cdot\mathbf S,\mathbf J]
          =[\mathbf L\cdot\mathbf S,\mathbf L]
          +[\mathbf L\cdot\mathbf S,\mathbf S]
          =0.
        \]</p>
        <p>也可从物理上理解：\(\mathbf L\cdot\mathbf S\) 是转动标量，和角动量矢量对易。</p>'''),
        ("d、e. 与 \(L^2,S^2\)", r'''<p>\(L^2\) 与每个 \(L_i\) 对易，又与 \(S_i\) 对易，所以</p>
        \[
          [\mathbf L\cdot\mathbf S,L^2]=0.
        \]</p>
        <p>同理</p>
        \[
          [\mathbf L\cdot\mathbf S,S^2]=0.
        \]</p>'''),
        ("f. 与 \(J^2\)", r'''<p>\[
          J^2=(\mathbf L+\mathbf S)^2
          =L^2+S^2+2\mathbf L\cdot\mathbf S.
        \]</p>
        <p>因此</p>
        \[
          [\mathbf L\cdot\mathbf S,J^2]
          =[\mathbf L\cdot\mathbf S,L^2]
          +[\mathbf L\cdot\mathbf S,S^2]
          +2[\mathbf L\cdot\mathbf S,\mathbf L\cdot\mathbf S]
          =0.
        \]</p>'''),
    ],
    r'''\[
      \boxed{
      \begin{aligned}
      [\mathbf L\cdot\mathbf S,\mathbf L]
      &=i\hbar(\mathbf L\times\mathbf S),\\
      [\mathbf L\cdot\mathbf S,\mathbf S]
      &=i\hbar(\mathbf S\times\mathbf L)
      =-i\hbar(\mathbf L\times\mathbf S),\\
      [\mathbf L\cdot\mathbf S,\mathbf J]&=0,\\
      [\mathbf L\cdot\mathbf S,L^2]&=0,\\
      [\mathbf L\cdot\mathbf S,S^2]&=0,\\
      [\mathbf L\cdot\mathbf S,J^2]&=0.
      \end{aligned}
      }
    \]''',
    r'''<p>a、b 的叉乘顺序和符号最容易错：\((\mathbf A\times\mathbf B)_i=\epsilon_{ijk}A_jB_k\)，且 \(L_i\) 与 \(S_j\) 对易，所以 \(\mathbf L\times\mathbf S=-(\mathbf S\times\mathbf L)\)。</p>
    <p>c、d、e、f 为零是因为 \(\mathbf L\cdot\mathbf S\) 是转动标量；\(J^2\) 也是标量，二者当然对易。</p>''',
)

body = f'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>氢原子精细结构</span>
    </div>
    <p class="kicker">Quantum Mechanics · Hydrogen Fine Structure</p>
    <h1>氢原子（超）精细结构 · 3 题详解</h1>
    <p class="sub">有效磁场估算、玻尔能量的精细结构常数形式、以及 \(\mathbf L\cdot\mathbf S\) 的六个对易式。每题都有“依据 → 流程 → 推导 → 结果 → 易错点”。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="outline_qm.html">← 返回量子力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
  </div>
</header>
<nav class="quicknav" aria-label="题目导航">
  <div class="quicknav-in">
    <span class="qn-label">作业</span>
    <a class="qlink" href="#q1">1 有效磁场</a>
    <a class="qlink" href="#q2">2 玻尔能量</a>
    <a class="qlink" href="#q3">3 六个对易式</a>
  </div>
</nav>
<main class="page">
  {cards["1"]}
  {cards["2"]}
  {cards["3"]}
</main>
<footer class="foot">
  <span>量子力学 · 氢原子（超）精细结构 3 题</span>
  <span><a href="outline_qm.html">返回量子力学提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 · 氢原子精细结构 3 题详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="氢原子（超）精细结构作业：有效磁场估算、玻尔能量和 L·S 的六个对易式详解。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
  .basisbox { margin:6px 0 10px; padding:10px 13px; border-radius:9px; background:#eef5ff; border:1px solid #cfe0f4; color:#2f4f6f; font-size:.86rem; line-height:1.65; }
  .flow { margin:10px 0 12px; border:1px solid #d8e5f2; border-radius:10px; overflow:hidden; background:#fbfdff; }
  .flow-h { padding:7px 12px; background:#eaf3fc; color:#315d8a; font-weight:700; font-size:.86rem; }
  .flow-wrap { overflow-x:auto; }
  .flow table { width:100%; border-collapse:collapse; font-size:.78rem; line-height:1.55; }
  .flow th { text-align:left; padding:6px 8px; background:#f2f8fe; color:#315d8a; border-bottom:1px solid #d8e5f2; white-space:nowrap; }
  .flow td { padding:6px 8px; border-bottom:1px solid #edf3f9; vertical-align:top; }
  .flow td.fs { white-space:nowrap; color:#315d8a; font-weight:700; width:5%; }
  .flow td.src { color:#6b7f92; font-size:.74rem; width:34%; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
