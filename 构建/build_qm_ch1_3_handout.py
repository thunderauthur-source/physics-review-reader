# -*- coding: utf-8 -*-
"""Build the 90-minute QM chapters 1-3 review handout."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_ch1_3_review_handout.html"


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


body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>第1–3章 90 分钟复习讲义</span>
    </div>
    <p class="kicker">Quantum Mechanics · 90-Minute Review Handout</p>
    <h1>量子力学 第1–3章 · 90 分钟复习讲义</h1>
    <p class="sub">两节课（2×45 分钟）带学生快速走完：波函数 → 定态方程 → 形式理论。每节都有“教师讲法 / 学生任务 / 关键结论 / 做题模板 / 易错点”，可直接照着讲。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="qm_ch2_3_derivations.html">第2–3章详细推导</a>
    </div>
    <div class="hero-meta">
      <span>2 节课</span>
      <span>第1–3章</span>
      <span>教师讲义 + 学生笔记</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="讲义导航">
  <div class="quicknav-in">
    <span class="qn-label">讲义</span>
    <a class="qlink" href="#plan">90 分钟总览</a>
    <a class="qlink" href="#ch1">第1章</a>
    <a class="qlink" href="#ch2a">第2章前半</a>
    <a class="qlink" href="#ch2b">第2章后半</a>
    <a class="qlink" href="#ch3">第3章</a>
    <a class="qlink" href="#thread">主线串讲</a>
    <a class="qlink" href="#formulas">公式速查</a>
    <a class="qlink" href="#templates">做题模板</a>
    <a class="qlink" href="#examples">课堂例题</a>
    <a class="qlink" href="#practice">配套练习</a>
    <a class="qlink" href="#mistakes">易错点</a>
    <a class="qlink" href="#tests">自测</a>
    <a class="qlink" href="#board">板书/PPT</a>
  </div>
</nav>

<main class="page">

<section class="guide-sec" id="plan">
  <div class="sec-head">
    <div class="sec-num">00</div>
    <div><h2>90 分钟总览：一条主线，两次课</h2><p>不是“把书念一遍”，而是把三章串成“态 → 演化 → 测量”的一条线。</p></div>
  </div>
  <div class="callout gold"><b>整门复习课的主线：</b>第1章回答“量子态是什么、概率怎么算”；第2章回答“态怎么随时间演化、为什么会有量子化”；第3章回答“怎么测量、为什么用线性代数”。</div>
  <div class="table-wrap">
  <table class="lesson-table">
    <thead><tr><th>时间</th><th>第一节课（45 分钟）</th><th>第二节课（45 分钟）</th></tr></thead>
    <tbody>
      <tr><td>0–4</td><td>开场：经典轨道 vs 量子波函数</td><td>复习：第2章的三个势（自由、δ、有限深）</td></tr>
      <tr><td>4–12</td><td>1.1–1.2 波函数与 Born 诠释</td><td>2.4–2.6 + 隧穿：只讲图像和结论</td></tr>
      <tr><td>12–18</td><td>1.4 归一化</td><td>3.1 希尔伯特空间与 Dirac 符号</td></tr>
      <tr><td>18–24</td><td>1.5 动量、期望值</td><td>3.2 可观测量与厄密算符</td></tr>
      <tr><td>24–29</td><td>1.6 不确定原理</td><td>3.3 本征函数、正交性</td></tr>
      <tr><td>29–35</td><td>2.1 定态与定态方程</td><td>3.4 广义统计诠释、测量展开</td></tr>
      <tr><td>35–42</td><td>2.2 无限深方势阱</td><td>3.5 对易子与不确定原理</td></tr>
      <tr><td>42–45</td><td>2.3 谐振子（结论为主）</td><td>3.6 测量实例 + 三章串讲</td></tr>
    </tbody>
  </table>
  </div>
  <div class="teacher"><b>教师讲法：</b>每节课只保留一条主线，不要按教材节号平均用力。第一节课结束时，学生必须能写出 \(\Psi\)、\(|\Psi|^2\)、定态方程、无限深势阱能级和谐振子能级；第二节课结束时，必须能解释“展开系数为什么是概率幅”。</div>
</section>

<section class="guide-sec" id="ch1">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>第1章：波函数</h2><p>关键词：概率幅、概率密度、归一化、期望值、不确定原理。</p></div></div>

  <h3>1.1 开场：从经典轨道到量子波函数</h3>
  <div class="teacher"><b>教师讲法：</b>先用一句话开场：“经典力学给的是 \(x(t)\)，量子力学给的是 \(\Psi(x,t)\)；\(x(t)\) 可以直接测，\(\Psi\) 本身不可测，只有 \(|\Psi|^2\) 给概率。”不要从历史讲起，直接进入状态描述。</div>
  <div class="keybox">
    \[
      i\hbar\frac{\partial\Psi(x,t)}{\partial t}
      =-\frac{\hbar^2}{2m}\frac{\partial^2\Psi(x,t)}{\partial x^2}
      +V(x,t)\Psi(x,t)
    \]
    <p>薛定谔方程是量子力学的“运动方程”。注意：时间一阶、空间二阶、带虚数 \(i\)。</p>
  </div>

  <h3>1.2 Born 诠释与归一化</h3>
  <div class="keybox">
    <p>概率密度：</p>
    \[
      \rho(x,t)=|\Psi(x,t)|^2,
      \qquad
      P(a\le x\le b)=\int_a^b|\Psi(x,t)|^2dx.
    \]
    <p>归一化：</p>
    \[
      \boxed{\int_{-\infty}^{\infty}|\Psi(x,t)|^2dx=1}.
    \]
  </div>
  <div class="student"><b>学生任务：</b>给一个波函数，先判断它能不能归一化；能归一化就定常数，不能归一化就说明它是平面波/散射态，需要用波包或盒归一化。</div>
  <div class="pitfall"><b>易错：</b>\(\Psi\) 本身不是概率，\(|\Psi|^2\) 才是概率密度；\(|\Psi|^2\) 可以大于 1；连续变量单点概率为零，只能问区间概率。</div>

  <h3>1.5 期望值、动量算符</h3>
  <div class="keybox">
    \[
      \langle Q\rangle=\int\Psi^*\hat Q\Psi\,dx,
      \qquad
      \hat p=-i\hbar\frac{\partial}{\partial x},
      \qquad
      \hat H=-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}+V.
    \]
    <p>如果只求位置期望，\(\langle x\rangle=\int x|\Psi|^2dx\)；求动量期望则用 \(\hat p\)，不能直接写“\(p=mv\)”。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>强调“算符是作用在波函数上的规则”。先让学生看到 \(-i\hbar\partial_x e^{ikx}=\hbar k e^{ikx}\)，再讲期望值公式，学生就不会觉得 \(\hat p\) 是凭空规定的。</div>

  <h3>1.6 不确定原理</h3>
  <div class="keybox">
    \[
      \boxed{\sigma_x\sigma_p\ge\frac{\hbar}{2}},
      \qquad
      \sigma_A^2=\langle A^2\rangle-\langle A\rangle^2.
    \]
    <p>不确定原理是态的统计散布，不是“测量仪器不够精确”。高斯波包取等号。</p>
  </div>
  <div class="student"><b>学生任务：</b>记住“方差 = 平方期望 − 期望平方”；做题先算 \(\langle x\rangle,\langle x^2\rangle\)，再开方。</div>
  <div class="pitfall"><b>易错：</b>把 \(\sigma_x\sigma_p\ge\hbar/2\) 写成 \(\ge\hbar\)；把不确定原理说成“测不准”；忘记取模平方。</div>

  <h3>第1章必须带走的 5 句话</h3>
  <ol class="checklist">
    <li><span class="dot"></span><span>\(\Psi\) 是概率幅，\(|\Psi|^2\) 是概率密度。</span></li>
    <li><span class="dot"></span><span>总概率为 1，波函数要归一化。</span></li>
    <li><span class="dot"></span><span>可观测量对应算符，\(\hat p=-i\hbar\partial_x\)。</span></li>
    <li><span class="dot"></span><span>期望值用 \(\int\Psi^*\hat Q\Psi dx\) 算。</span></li>
    <li><span class="dot"></span><span>\(\sigma_x\sigma_p\ge\hbar/2\)，这是态的内禀性质。</span></li>
  </ol>
</section>

<section class="guide-sec" id="ch2a">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>第2章前半：定态、无限深势阱、谐振子</h2><p>关键词：分离变量、边界条件、量子化、节点、零点能。</p></div></div>

  <h3>2.1 定态：把时间分离出去</h3>
  <div class="keybox">
    <p>若 \(V=V(x)\)，令 \(\Psi(x,t)=\psi(x)e^{-iEt/\hbar}\)，得到：</p>
    \[
      \boxed{-\frac{\hbar^2}{2m}\psi''(x)+V(x)\psi(x)=E\psi(x)}.
    \]
    <p>这是哈密顿量的本征值方程；\(E\) 是能量本征值。|\(\Psi|^2=|\psi|^2\) 不随时间变化。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>把“定态”讲成“能量确定的态”，不要讲成“什么都不动”。时间因子只是整体相位，不改变概率密度。</div>

  <h3>2.2 无限深方势阱：第一道标准题</h3>
  <div class="keybox">
    <p>\(V=0\)（\(0\lt x\lt a\)），外部 \(V=\infty\)。边界条件 \(\psi(0)=\psi(a)=0\)：</p>
    \[
      \psi_n(x)=\sqrt{\frac2a}\sin\frac{n\pi x}{a},
      \qquad
      \boxed{E_n=\frac{n^2\pi^2\hbar^2}{2ma^2}},
      \qquad n=1,2,3,\dots
    \]
    <p>第 \(n\) 个态有 \(n-1\) 个内部节点；基态 \(n=1\)，没有节点。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>按“四步”写：① 势垒外 \(\psi=0\)；② 势阱内解 \(e^{\pm ikx}\)，改写成 \(\sin\)；③ 边界给 \(ka=n\pi\)；④ 归一化。不要一上来就背能级公式。</div>
  <div class="student"><b>学生任务：</b>会推 \(E_n\propto1/a^2\)；会数节点；会把 \(n=1,2,3\) 的波函数画出来。</div>
  <div class="pitfall"><b>易错：</b>\(n\) 从 1 开始，不是 0；节点数 \(n-1\)；无限深势阱的基态能量不是零；宽度加倍能量变为 \(1/4\)。</div>

  <h3>2.3 谐振子：等间距能级与零点能</h3>
  <div class="keybox">
    \[
      V(x)=\frac12m\omega^2x^2,
      \qquad
      \boxed{E_n=\left(n+\frac12\right)\hbar\omega},
      \qquad n=0,1,2,\dots
    \]
    <p>\(\omega=\sqrt{k/m}\)；基态 \(E_0=\frac12\hbar\omega\neq0\)；波函数含 Hermite 多项式 \(H_n\)，宇称 \((-1)^n\)。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>不推 Hermite 方程，只讲三件事：能级等间距；零点能不能去掉；升降算符 \(a_\pm\) 把 \(n\) 变 \(n\pm1\)。可以用“阶梯”图让学生记住。</div>
  <div class="student"><b>学生任务：</b>知道 \(E_n\)、零点能、\(a_\pm\) 的升降步长 \(\hbar\omega\)；知道经典极限是大量子数、相邻能级差相对变小。</div>
  <div class="pitfall"><b>易错：</b>把零点能说成“误差”；把 \(E_n\) 写成 \(n\hbar\omega\)；把 \(a_+\) 和 \(a_-\) 的升降方向写反。</div>
</section>

<section class="guide-sec" id="ch2b">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>第2章后半：自由粒子、δ 势、有限深势阱、隧穿</h2><p>关键词：连续谱、束缚态、超越方程、指数衰减。</p></div></div>

  <div class="teacher"><b>教师讲法：</b>这一部分只讲“图像 + 结论”，不展开数值求解。每个势用一句话、一张图、一条关键结论讲完。</div>
  <div class="table-wrap">
  <table class="lesson-table">
    <thead><tr><th>势场</th><th>能谱/结论</th><th>一句话图像</th></tr></thead>
    <tbody>
      <tr><td>自由粒子 \(V=0\)</td><td>连续谱；平面波 \(e^{ikx}\)，\(E=\hbar^2k^2/(2m)\)</td><td>平面波不可归一，实际用波包</td></tr>
      <tr><td>δ 势 \(V=-\alpha\delta(x)\)</td><td>唯一束缚态 \(E=-\dfrac{m\alpha^2}{2\hbar^2}\)；散射态连续</td><td>一维 δ 吸引力刚好有一个束缚态</td></tr>
      <tr><td>有限深势阱</td><td>有限个束缚态；由偶/奇超越方程决定</td><td>阱越深越宽，束缚态越多</td></tr>
      <tr><td>势垒隧穿</td><td>\(T>0\)，薄垒近似 \(T\approx e^{-2\kappa L}\)</td><td>经典禁止区波函数指数衰减</td></tr>
    </tbody>
  </table>
  </div>
  <div class="keybox">
    <p>隧穿的关键不是“粒子有能量穿墙”，而是“波函数在禁止区不为零”：</p>
    \[
      \kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar},
      \qquad
      \psi\propto e^{-\kappa x}.
    \]
  </div>
  <div class="pitfall"><b>易错：</b>自由粒子 \(E\) 连续，不能说“能级 \(n\)”；δ 势的束缚态不是无限多个；有限深阱的束缚态数量有限；隧穿概率不是 1。</div>
</section>

<section class="guide-sec" id="ch3">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>第3章：形式理论</h2><p>关键词：希尔伯特空间、厄密算符、本征态、测量、对易子、Dirac 符号。</p></div></div>

  <h3>3.1 希尔伯特空间与 Dirac 符号</h3>
  <div class="keybox">
    <p>量子态是希尔伯特空间中的矢量：</p>
    \[
      |\psi\rangle,\qquad
      \langle\phi|\psi\rangle=\int\phi^*\psi\,dx,\qquad
      \langle\phi|\psi\rangle^*=\langle\psi|\phi\rangle.
    \]
    <p>正交归一基：\(\langle e_m|e_n\rangle=\delta_{mn}\)；完备性：</p>
    \[
      \sum_n|e_n\rangle\langle e_n|=1.
    \]
  </div>
  <div class="teacher"><b>教师讲法：</b>把 \(|\psi\rangle\) 讲成“没有固定表象的态矢量”，把 \(\psi(x)\) 讲成“它在位置基上的分量”；同一个态可以在能量基、动量基上展开。</div>

  <h3>3.2 可观测量、厄密算符与本征函数</h3>
  <div class="keybox">
    <p>\(\hat Q\) 是厄密算符：</p>
    \[
      \langle f|\hat Qg\rangle=\langle\hat Qf|g\rangle.
    \]
    <p>三个基本性质：本征值实数；不同本征值的本征函数正交；本征函数构成完备基。</p>
    \[
      \hat Q|q_n\rangle=q_n|q_n\rangle.
    \]
  </div>
  <div class="teacher"><b>教师讲法：</b>不要只背“厄密算符本征值实数”，要让学生知道它是“测量结果必须是实数”的数学保证；正交性保证不同结果可以区分。</div>
  <div class="pitfall"><b>易错：</b>厄密 ≠ 酉；简并子空间里的本征函数不一定自动正交，需要重新选基；本征函数必须满足边界条件。</div>

  <h3>3.4 广义统计诠释：展开系数就是概率幅</h3>
  <div class="keybox">
    <p>把态按某个可观测量的本征基展开：</p>
    \[
      |\psi\rangle=\sum_nc_n|q_n\rangle,
      \qquad
      c_n=\langle q_n|\psi\rangle.
    \]
    <p>测量 \(\hat Q\) 得到 \(q_n\) 的概率：</p>
    \[
      \boxed{P(q_n)=|c_n|^2},
      \qquad
      \langle Q\rangle=\sum_nq_n|c_n|^2.
    \]
    <p>测量后态坍缩到对应的本征态；简并时要投影到本征子空间。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>这是第3章最重要的一张幻灯片。把“展开—投影—模平方—坍缩”四步写在黑板上，后面所有测量题都套这四步。</div>

  <h3>3.5 对易子与不确定原理</h3>
  <div class="keybox">
    \[
      [\hat A,\hat B]=\hat A\hat B-\hat B\hat A,
      \qquad
      [\hat x,\hat p]=i\hbar.
    \]
    \[
      \sigma_A\sigma_B\ge\frac12\left|\langle[\hat A,\hat B]\rangle\right|.
    \]
    <p>若 \([\hat A,\hat B]=0\)，则两者可以有共同本征态；若不对易，则一般不能同时确定。</p>
  </div>
  <div class="student"><b>学生任务：</b>会用 \([x,p]\) 推出 \(\sigma_x\sigma_p\ge\hbar/2\)；会判断两个算符是否对易；知道“对易”与“测量顺序”的关系。</div>
  <div class="pitfall"><b>易错：</b>把 \([x,p]=i\hbar\) 写成 \(-i\hbar\)；把“不对易”说成“不能测”；忽略 \(\langle[\hat A,\hat B]\rangle\) 中的期望值。</div>

  <h3>3.6 三章串成一条线</h3>
  <div class="keybox">
    <p><b>态</b>：\(\Psi(x,t)\) 或 \(|\psi\rangle\)；</p>
    <p><b>演化</b>：薛定谔方程；定态是 \(H\) 的本征态；</p>
    <p><b>测量</b>：可观测量是厄密算符；展开系数 \(c_n\) 给概率；测量后坍缩；</p>
    <p><b>约束</b>：不对易的算符给出不确定原理。</p>
  </div>
</section>

<section class="guide-sec" id="thread">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>主线串讲：用一道题把三章串起来</h2><p>无限深势阱 + 叠加态 + 能量测量。</p></div></div>
  <div class="problem"><span class="problem-label">课堂演示</span>
    <p>无限深势阱中，粒子处于</p>
    \[
      \Psi(x,0)=\frac{1}{\sqrt2}\left[\psi_1(x)+\psi_2(x)\right].
    \]
    <p>问：(1) 测量能量得 \(E_1,E_2\) 的概率？(2) 能量期望值？(3) 若测得 \(E_1\)，态变成什么？</p>
  </div>
  <ol class="steps">
    <li><div class="step-title">写能级</div><div class="step-body">\[
      E_n=\frac{n^2\pi^2\hbar^2}{2ma^2}.
    \]</div></li>
    <li><div class="step-title">展开系数</div><div class="step-body">\[
      c_1=\frac{1}{\sqrt2},\quad c_2=\frac{1}{\sqrt2}.
    \]</div></li>
    <li><div class="step-title">概率与期望</div><div class="step-body">\[
      P(E_1)=P(E_2)=\frac12,\qquad
      \langle E\rangle=\frac{E_1+E_2}{2}=\frac{5\pi^2\hbar^2}{4ma^2}.
    \]</div></li>
    <li><div class="step-title">测量后的态</div><div class="step-body">若测得 \(E_1\)，态坍缩为 \(\psi_1(x)\)；再测能量必得 \(E_1\)。</div></li>
  </ol>
  <div class="teacher"><b>教师讲法：</b>这一道题同时用了第1章的归一化、第2章的无限深势阱、第3章的展开和测量。讲完这一题，三章就串起来了。</div>
</section>

<section class="guide-sec" id="formulas">
  <div class="sec-head"><div class="sec-num">06</div><div><h2>关键结论速查</h2><p>考前最后一遍，只看这一页。</p></div></div>
  <div class="table-wrap">
  <table class="handout-table">
    <thead><tr><th>章节</th><th>结论</th><th>要点</th></tr></thead>
    <tbody>
      <tr><td>第1章</td><td>\(\rho=|\Psi|^2\)，\(\int|\Psi|^2dx=1\)</td><td>概率幅 vs 概率密度</td></tr>
      <tr><td>第1章</td><td>\(\langle Q\rangle=\int\Psi^*\hat Q\Psi dx\)，\(\hat p=-i\hbar\partial_x\)</td><td>先归一化再算期望</td></tr>
      <tr><td>第1章</td><td>\(\sigma_x\sigma_p\ge\hbar/2\)</td><td>态的散布，不是仪器误差</td></tr>
      <tr><td>第2章</td><td>\(H\psi=E\psi\)，\(\Psi=\psi e^{-iEt/\hbar}\)</td><td>定态 = 能量本征态</td></tr>
      <tr><td>第2章</td><td>无限深势阱：\(E_n=n^2\pi^2\hbar^2/(2ma^2)\)</td><td>\(n=1,2,\dots\)，节点 \(n-1\)</td></tr>
      <tr><td>第2章</td><td>谐振子：\(E_n=(n+\frac12)\hbar\omega\)</td><td>等间距；零点能 \(\frac12\hbar\omega\)</td></tr>
      <tr><td>第2章</td><td>δ 势：\(E=-m\alpha^2/(2\hbar^2)\)</td><td>唯一束缚态；波函数 \(e^{-\kappa|x|}\)</td></tr>
      <tr><td>第2章</td><td>隧穿 \(T\approx e^{-2\kappa L}\)</td><td>禁止区指数衰减</td></tr>
      <tr><td>第3章</td><td>厄密算符：实本征值、正交本征函数、完备</td><td>对应可观测量</td></tr>
      <tr><td>第3章</td><td>\(\langle q_n|\psi\rangle=c_n\)，\(P=|c_n|^2\)</td><td>测量 = 投影</td></tr>
      <tr><td>第3章</td><td>\([\hat A,\hat B]=0\) → 共同本征态；不对易 → 不确定</td><td>\([x,p]=i\hbar\)</td></tr>
    </tbody>
  </table>
  </div>
</section>

<section class="guide-sec" id="templates">
  <div class="sec-head"><div class="sec-num">07</div><div><h2>做题模板：六类题，一套语言</h2><p>先把步骤写出来，再代数。</p></div></div>

  <div class="template"><h3>模板 A：归一化</h3><ol>
    <li>写清区间和波函数；</li>
    <li>列 \(\int|\psi|^2dx=1\)；</li>
    <li>分段积分；</li>
    <li>求 \(|A|\)，相位任意；</li>
    <li>检查量纲/能否归一。</li>
  </ol></div>

  <div class="template"><h3>模板 B：期望值/不确定度</h3><ol>
    <li>先归一化；</li>
    <li>写算符 \(\hat Q\)；</li>
    <li>算 \(\langle Q\rangle=\int\psi^*\hat Q\psi dx\)；</li>
    <li>算 \(\langle Q^2\rangle\)；</li>
    <li>\(\sigma_Q^2=\langle Q^2\rangle-\langle Q\rangle^2\)，再开方。</li>
  </ol></div>

  <div class="template"><h3>模板 C：定态/势阱</h3><ol>
    <li>分区域写 \(V(x)\)；</li>
    <li>势垒外/边界附近先处理 \(\psi=0\) 或衰减；</li>
    <li>阱内解 \(\sin/\cos\) 或 \(e^{\pm ikx}\)；</li>
    <li>边界条件定 \(k\)、\(E\)；</li>
    <li>数节点、判断基态/激发态。</li>
  </ol></div>

  <div class="template"><h3>模板 D：谐振子</h3><ol>
    <li>写 \(E_n=(n+\frac12)\hbar\omega\)；</li>
    <li>要升降就用 \(a_\pm\)，步长 \(\hbar\omega\)；</li>
    <li>若求 \(\langle x\rangle,\langle x^2\rangle,\langle p\rangle,\langle p^2\rangle\)，用 \(x\propto a_++a_-\)；</li>
    <li>用 \(\langle V\rangle=\langle T\rangle=E_n/2\) 检查。</li>
  </ol></div>

  <div class="template"><h3>模板 E：算符本征与测量</h3><ol>
    <li>先确认 \(\hat Q\) 是厄密算符；</li>
    <li>解 \(\hat Q|q_n\rangle=q_n|q_n\rangle\)；</li>
    <li>把态展开 \(|\psi\rangle=\sum c_n|q_n\rangle\)；</li>
    <li>概率 \(P_n=|c_n|^2\)；</li>
    <li>测量后坍缩到对应本征态；简并时投影到子空间。</li>
  </ol></div>

  <div class="template"><h3>模板 F：对易子与不确定</h3><ol>
    <li>写 \([A,B]=AB-BA\)；</li>
    <li>用 \([x,p]=i\hbar\) 和乘积法则；</li>
    <li>若 \([A,B]=0\)，可共同本征；否则用不确定关系；</li>
    <li>不确定关系右侧要算 \(\langle[A,B]\rangle\)，不是直接写数值。</li>
  </ol></div>
</section>

<section class="guide-sec" id="examples">
  <div class="sec-head"><div class="sec-num">08</div><div><h2>课堂例题：四道就够</h2><p>每道都配“先想什么、怎么做、怎么检查”。</p></div></div>

  <article class="qcard" id="ex1">
    <div class="qhead"><div class="qnum">例1</div><h2>归一化：\(\psi=A x(a-x)\)</h2><span class="tag">第1章</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>粒子在 \(0\lt x\lt a\) 内，\(\psi(x)=Ax(a-x)\)，其余为零。求 \(A\) 和 \(\langle x\rangle\)。</p></div>
      <div class="callout gold"><b>先想：</b>先归一化，再算期望；不要看到 \(A\) 就先猜。</div>
      <div class="result"><span class="result-label">解</span>
        <p>\[
          \int_0^aA^2x^2(a-x)^2dx=1
          \Rightarrow A=\sqrt{\frac{30}{a^5}}.
        \]</p>
        <p>\[
          \langle x\rangle
          =\int_0^ax|\psi|^2dx=\frac a2
        \]</p>
        <p>对称性检查：\(|\psi|^2\) 关于 \(a/2\) 对称，所以 \(\langle x\rangle=a/2\)，不用硬算也知道。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="ex2">
    <div class="qhead"><div class="qnum">例2</div><h2>叠加态测能量</h2><span class="tag">第2+3章</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>无限深势阱中 \(\Psi=(1/\sqrt2)(\psi_1+\psi_2)\)。求测 \(E_1,E_2\) 的概率、能量期望值、测得 \(E_1\) 后的态。</p></div>
      <div class="callout gold"><b>先想：</b>\(\psi_n\) 是 \(H\) 的正交本征态；系数模平方就是概率。</div>
      <div class="result"><span class="result-label">解</span>
        <p>\[
          P(E_1)=P(E_2)=\frac12,\quad
          \langle E\rangle=\frac{E_1+E_2}{2}.
        \]</p>
        <p>测得 \(E_1\) 后，态坍缩为 \(\psi_1\)；再测能量必得 \(E_1\)。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="ex3">
    <div class="qhead"><div class="qnum">例3</div><h2>谐振子的平方期望</h2><span class="tag">第2章</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>谐振子处于第 \(n\) 个定态，求 \(\langle x^2\rangle,\langle p^2\rangle\) 和 \(\sigma_x\sigma_p\)。</p></div>
      <div class="callout gold"><b>先想：</b>用 \(x\propto a_++a_-\)，\(p\propto a_+-a_-\)；不要积分 Hermite 多项式。</div>
      <div class="result"><span class="result-label">解</span>
        <p>\[
          \langle x^2\rangle=\left(n+\frac12\right)\frac{\hbar}{m\omega},
          \quad
          \langle p^2\rangle=\left(n+\frac12\right)m\hbar\omega.
        \]</p>
        <p>\[
          \sigma_x\sigma_p=\left(n+\frac12\right)\hbar
          \ge\frac{\hbar}{2}.
        \]</p>
        <p>只有基态 \(n=0\) 取等号，是高斯基态的最小不确定态。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="ex4">
    <div class="qhead"><div class="qnum">例4</div><h2>一般的两态测量</h2><span class="tag">第3章</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>\(\hat Q|1\rangle=q_1|1\rangle,\hat Q|2\rangle=q_2|2\rangle\)，\(|\psi\rangle=(2|1\rangle+i|2\rangle)/\sqrt5\)。求测量概率和期望值。</p></div>
      <div class="callout gold"><b>先想：</b>先检查归一化：\((|2|^2+|i|^2)/5=1\)；概率是 \(|c_n|^2\)。</div>
      <div class="result"><span class="result-label">解</span>
        <p>\[
          P(q_1)=\frac45,\quad P(q_2)=\frac15,\quad
          \langle Q\rangle=\frac{4q_1+q_2}{5}.
        \]</p>
        <p>测得 \(q_1\) 后，态变为 \(|1\rangle\)；测得 \(q_2\) 后变为 \(|2\rangle\)。</p>
      </div>
    </div>
  </article>
</section>


<section class="guide-sec" id="practice">
  <div class="sec-head"><div class="sec-num">08+</div><div><h2>配套练习：PPT / 作业里的 5 道题</h2><p>可作为课堂机动练习或课后作业；每题都标了来源。</p></div></div>

  <article class="qcard" id="prac1">
    <div class="qhead"><div class="qnum">练1</div><h2>高斯型波函数：A、势场、期望值与不确定原理</h2><span class="tag">课件 2-5 p05</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>质量为 \(m\) 的粒子处于</p>
        \[
          \Psi(x,t)=Ae^{-a[(mx^2/\hbar)+it]},
        \]
        <p>其中 \(A,a\) 为正实数。求：(a) \(A\)；(b) 使 \(\Psi\) 满足薛定谔方程的势能 \(V(x)\)；(c) \(\langle x\rangle,\langle x^2\rangle,\langle p\rangle,\langle p^2\rangle\)；(d) \(\sigma_x,\sigma_p\)，并检验不确定原理。</p>
      </div>
      <div class="callout gold"><b>思路：</b>先归一化；再分别对 \(t\) 和 \(x\) 求导代回 TDSE 找 \(V\)；最后用高斯积分算期望和方差。</div>
      <div class="result"><span class="result-label">逐步解</span>
        <p><b>(a)</b> \(|\Psi|^2=A^2e^{-2amx^2/\hbar}\)，用 \(\int e^{-\alpha x^2}dx=\sqrt{\pi/\alpha}\)：</p>
        \[
          A=\left(\frac{2am}{\pi\hbar}\right)^{1/4}.
        \]
        <p><b>(b)</b> \(i\hbar\partial_t\Psi=a\hbar\Psi\)，而</p>
        \[
          -\frac{\hbar^2}{2m}\partial_x^2\Psi
          =\left(a\hbar-2ma^2x^2\right)\Psi.
        \]
        <p>代回 TDSE 得</p>
        \[
          \boxed{V(x)=2ma^2x^2},
        \]
        <p>即谐振子势，\(\omega=2a\)，基态能量 \(E=a\hbar=\frac12\hbar\omega\)。</p>
        <p><b>(c)</b> 高斯分布关于 \(x=0\) 对称，所以</p>
        \[
          \langle x\rangle=0,\qquad
          \langle x^2\rangle=\frac{\hbar}{4am},\qquad
          \langle p\rangle=0,\qquad
          \langle p^2\rangle=ma\hbar.
        \]
        <p><b>(d)</b> \[
          \sigma_x=\sqrt{\langle x^2\rangle},\quad
          \sigma_p=\sqrt{\langle p^2\rangle},\quad
          \sigma_x\sigma_p=\frac{\hbar}{2}.
        \]
        <p>正好取不确定原理的下限，是高斯最小不确定波包。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="prac2">
    <div class="qhead"><div class="qnum">练2</div><h2>谐振子第 n 个激发态的 \(\langle V\rangle\)</h2><span class="tag">课件 3-3 p11</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>计算谐振子势能第 \(n\) 个激发态上的平均值 \(\langle V\rangle\)。</p></div>
      <div class="callout gold"><b>思路：</b>用 \(x\propto a_++a_-\)，\(x^2\) 只保留对角部分，再用 \(\langle V\rangle=\frac12m\omega^2\langle x^2\rangle\)。</div>
      <div class="result"><span class="result-label">解</span>
        \[
          x=\sqrt{\frac{\hbar}{2m\omega}}(a_++a_-),
          \quad
          x^2=\frac{\hbar}{2m\omega}
          \left(a_+^2+a_-^2+2N+1\right).
        \]
        <p>在 \(|n\rangle\) 上，只有 \(2N+1\) 有对角贡献，且 \(\langle N\rangle=n\)：</p>
        \[
          \langle x^2\rangle=\left(n+\frac12\right)\frac{\hbar}{m\omega}.
        \]
        \[
          \langle V\rangle=\frac12m\omega^2\langle x^2\rangle
          =\frac12\left(n+\frac12\right)\hbar\omega
          =\boxed{\frac12E_n}.
        \]
        <p>同理 \(\langle T\rangle=\frac12E_n\)，这是谐振子定态的维里定理。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="prac3">
    <div class="qhead"><div class="qnum">练3</div><h2>无限深势阱：\(\Psi(x,0)=Ax(a-x)\) 的演化</h2><span class="tag">课件 3-2 p10</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>无限深势阱 \(0\lt x\lt a\) 中，初始波函数 \(\Psi(x,0)=Ax(a-x)\)，阱外为零。求 \(A\)、展开系数 \(c_n\) 和 \(\Psi(x,t)\)。</p></div>
      <div class="callout gold"><b>思路：</b>先归一化；再用 \(\psi_n=\sqrt{2/a}\sin(nπx/a)\) 投影；最后加上时间因子 \(e^{-iE_nt/\hbar}\)。</div>
      <div class="result"><span class="result-label">解</span>
        <p>由 \(\int_0^aA^2x^2(a-x)^2dx=1\)：</p>
        \[
          A=\sqrt{\frac{30}{a^5}}.
        \]
        <p>\[
          c_n=\sqrt{\frac{2}{a}}\int_0^a
          \sqrt{\frac{30}{a^5}}x(a-x)\sin\frac{nπx}{a}dx.
        \]</p>
        <p>用 \(\int_0^\pi y(\pi-y)\sin ny\,dy=4/n^3\)（\(n\) 奇），\(n\) 偶为 0：</p>
        \[
          c_n=\begin{cases}
          \dfrac{8\sqrt{15}}{\pi^3n^3},&n\text{ 奇},\\
          0,&n\text{ 偶}.
          \end{cases}
        \]
        <p>因此</p>
        \[
          \boxed{
          \Psi(x,t)=\sum_{n\text{ 奇}}
          \frac{8\sqrt{15}}{\pi^3n^3}
          \sqrt{\frac2a}\sin\frac{nπx}{a}
          e^{-iE_nt/\hbar}
          }.
        \]
        <p>检查：\(\sum|c_n|^2=1\)；偶 \(n\) 的系数为零，因为初态关于 \(x=a/2\) 对称。</p>
      </div>
    </div>
  </article>

  <article class="qcard" id="prac4">
    <div class="qhead"><div class="qnum">练4</div><h2>三道无限深势阱概念自测</h2><span class="tag">课件 3-2 p11</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>关于 \(E_n=n^2π^2\hbar^2/(2ma^2)\)，下列哪项正确？<br>A. 相邻能级差为常量　B. 基态能量为零　C. \(E_n\propto n\)　D. \(E_n\propto n^2\)。</p></div>
      <div class="result"><span class="result-label">答案</span><p>选 <b>D</b>。相邻能级差 \(E_{n+1}-E_n\propto2n+1\) 不是常量；基态 \(E_1\ne0\)；能量与 \(n^2\) 成正比。</p></div>
    </div>
  </article>

  <article class="qcard" id="prac5">
    <div class="qhead"><div class="qnum">练5</div><h2>证明乘积的对易式</h2><span class="tag">作业：不确定原理 Q2</span></div>
    <div class="qbody">
      <div class="problem"><span class="problem-label">题目</span><p>证明 \([A,BC]=A[B,C]+[A,C]B\)。</p></div>
      <div class="callout gold"><b>思路：</b>按定义展开，插项或直接分配；把 \(BC\) 看成一个算符乘积。</div>
      <div class="result"><span class="result-label">证明</span>
        \[
          [A,BC]=ABC-BCA
          =A(BC-CB)+(AC-CA)B
          =A[B,C]+[A,C]B.
        \]
        <p>也可写成 \([A,BC]=[A,B]C+B[A,C]\)；两种写法等价，取决于你想把哪一个因子提出来。</p>
      </div>
    </div>
  </article>
</section>

<section class="guide-sec" id="mistakes">
  <div class="sec-head"><div class="sec-num">09</div><div><h2>学生最常错的 12 个点</h2><p>每一条都可以在课上用一句话点破。</p></div></div>
  <div class="pitfall"><ol>
    <li>把 \(\Psi\) 当概率；忘记 \(|\Psi|^2\)。</li>
    <li>不归一化就直接算期望。</li>
    <li>无限深势阱的 \(n\) 从 0 开始写。</li>
    <li>节点数写成 \(n\)，实际是 \(n-1\)。</li>
    <li>谐振子零点能写成 0。</li>
    <li>把 \(\langle x^2\rangle\) 当成 \(\langle x\rangle^2\)。</li>
    <li>动量算符漏掉 \(-i\hbar\) 或符号。</li>
    <li>把厄密算符和酉算符混为一谈。</li>
    <li>简并本征态直接说“正交”（需要选基）。</li>
    <li>把展开系数 \(c_n\) 当概率，忘记模平方。</li>
    <li>测量后不更新态，仍用原来的叠加态。</li>
    <li>把“不对易”直接说成“不能测量”。</li>
  </ol></div>
</section>

<section class="guide-sec" id="tests">
  <div class="sec-head"><div class="sec-num">10</div><div><h2>10 道自测：先做再展开</h2><p>建议作为两节课的课后自测。</p></div></div>

  <details class="q-card"><summary>Q1　\(|\Psi|^2\) 是概率还是概率密度？单点概率是多少？</summary><div class="q-answer"><p>\(|\Psi|^2\) 是概率密度；连续变量单点概率为零，只能问区间概率 \(\int_a^b|\Psi|^2dx\)。</p></div></details>

  <details class="q-card"><summary>Q2　归一化条件写出来。</summary><div class="q-answer"><p>\[ \int_{-\infty}^{\infty}|\Psi(x,t)|^2dx=1. \]</p></div></details>

  <details class="q-card"><summary>Q3　无限深势阱宽度加倍，\(E_1\) 怎么变？</summary><div class="q-answer"><p>\(E_1\propto1/a^2\)，能量变为原来的 \(1/4\)。</p></div></details>

  <details class="q-card"><summary>Q4　无限深势阱第 \(n\) 个定态有几个内部节点？</summary><div class="q-answer"><p>\(n-1\) 个；基态没有节点。</p></div></details>

  <details class="q-card"><summary>Q5　谐振子基态能量是多少？为什么不是零？</summary><div class="q-answer"><p>\(E_0=\frac12\hbar\omega\)；零点能来自不确定原理。</p></div></details>

  <details class="q-card"><summary>Q6　\(\hat p\) 的表达式是什么？\(\hat p e^{ikx}\) 等于什么？</summary><div class="q-answer"><p>\(\hat p=-i\hbar\partial_x\)；\(\hat p e^{ikx}=\hbar k e^{ikx}\)。</p></div></details>

  <details class="q-card"><summary>Q7　厄密算符的三个基本性质？</summary><div class="q-answer"><p>本征值实数；不同本征值的本征函数正交；本征函数构成完备基。</p></div></details>

  <details class="q-card"><summary>Q8　\(|\psi\rangle=\sum c_n|q_n\rangle\)，测量 \(Q\) 得 \(q_n\) 的概率是什么？</summary><div class="q-answer"><p>\(P(q_n)=|c_n|^2\)，其中 \(c_n=\langle q_n|\psi\rangle\)。</p></div></details>

  <details class="q-card"><summary>Q9　\([x,p]=?\) 它给出什么不确定关系？</summary><div class="q-answer"><p>\([x,p]=i\hbar\)；\(\sigma_x\sigma_p\ge\hbar/2\)。</p></div></details>

  <details class="q-card"><summary>Q10　测量后态如何变化？简并时呢？</summary><div class="q-answer"><p>非简并：坍缩到对应本征态；简并：投影到相应本征子空间，之后可选一组正交基。</p></div></details>
</section>

<section class="guide-sec" id="board">
  <div class="sec-head"><div class="sec-num">11</div><div><h2>板书 / PPT 建议</h2><p>两节课各 8–10 页就够，不要堆公式。</p></div></div>
  <div class="board">
    <p><b>第一节课黑板：</b>左边写“态：\(\Psi\)、\(|\Psi|^2\)、归一化”；中间写“演化：\(H\psi=E\psi\)”；右边写“两个模型：无限深势阱、谐振子”。</p>
    <p><b>第二节课黑板：</b>左边写“\(|\psi\rangle=\sum c_n|f_n\rangle\)”，中间写“\(c_n=\langle f_n|\psi\rangle\)，\(P=|c_n|^2\)”，右边写“\([A,B]\ne0\) → 不确定”。</p>
    <p><b>PPT 只放：</b>1. 三个问题；2. 波函数/Born；3. 归一化；4. 定态方程；5. 无限深势阱；6. 谐振子；7. Dirac 符号；8. 测量展开；9. 对易与不确定；10. 一张总结图。</p>
  </div>
  <div class="teacher"><b>最后 2 分钟：</b>让学生合上笔记，口答三句话：\(\Psi\) 是什么？定态方程是什么？测量概率怎么算？能答出来，这节课就达到了目的。</div>
</section>

</main>

<footer class="foot">
  <span>量子力学 第1–3章 · 90 分钟复习讲义</span>
  <span><a href="outline_qm.html">返回量子力学提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 第1–3章 · 90 分钟复习讲义</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学第1–3章90分钟复习讲义：教学思路、关键结论、做题模板、课堂例题与自测。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .guide-sec { scroll-margin-top: 78px; margin: 22px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:38px; height:38px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#e9f6f1; color:#1f7a66; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.25rem; }
  .sec-head p { margin:4px 0 0; color:var(--muted); font-size:.88rem; }
  .teacher { margin:10px 0; padding:10px 13px; border-radius:9px; background:#eef6ff; border:1px solid #cfe0f4; color:#2f4f6f; font-size:.92rem; line-height:1.65; }
  .student { margin:10px 0; padding:10px 13px; border-radius:9px; background:#effaf4; border:1px solid #cde9db; color:#285f4b; font-size:.92rem; line-height:1.65; }
  .pitfall { margin:10px 0; padding:10px 13px; border-radius:9px; background:#fff3f5; border:1px solid #f4ccd3; color:#7b3040; font-size:.92rem; line-height:1.65; }
  .keybox { margin:10px 0; padding:12px 14px; border-radius:10px; background:#fffdf3; border:1px solid #ead9a8; }
  .template { margin:12px 0; padding:12px 15px; border:1px solid #d7e6df; border-radius:10px; background:#fbfefc; }
  .template h3 { margin:0 0 6px; }
  .template ol { margin:0; padding-left:22px; }
  .lesson-table { width:100%; border-collapse:collapse; font-size:.82rem; }
  .lesson-table th, .lesson-table td { border-bottom:1px solid #e3eee9; padding:7px 8px; vertical-align:top; }
  .lesson-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .handout-table { width:100%; border-collapse:collapse; font-size:.86rem; }
  .handout-table th, .handout-table td { border-bottom:1px solid #e3eee9; padding:8px; vertical-align:top; }
  .handout-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .board { margin:10px 0; padding:12px 15px; border-radius:10px; background:#243447; color:#f3f7fb; line-height:1.7; }
  .board p { margin:6px 0; }
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
  .checklist .dot { display:inline-block; width:6px; height:6px; margin-right:8px; border-radius:50%; background:#2d9b7f; vertical-align:middle; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
