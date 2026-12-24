# -*- coding: utf-8 -*-
"""Build the detailed derivation supplement for QM chapters 2-3."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_ch2_3_derivations.html"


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


def sec(sid, num, title, source, body):
    return f'''
<section class="deriv-sec" id="{sid}">
  <div class="sec-head">
    <div class="sec-num">{num}</div>
    <div><h2>{title}</h2><span class="src-tag">来源：{source}</span></div>
  </div>
  {body}
</section>'''


body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>第2–3章 详细推导附册</span>
    </div>
    <p class="kicker">Quantum Mechanics · Detailed Derivations</p>
    <h1>量子力学 第2–3章 · 详细推导附册</h1>
    <p class="sub">配合《第1–3章 90分钟复习讲义》使用。第2章从定态方程到六个标准势场，第3章从希尔伯特空间到测量与不确定原理；每一节都尽量把“为什么能这样写”补全。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="qm_ch1_3_review_handout.html">← 返回90分钟讲义</a>
      <a class="btn btn-ghost" href="outline_qm.html">量子力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
    <div class="hero-meta"><span>第2–3章</span><span>逐节推导</span><span>学生自学版</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="推导导航">
  <div class="quicknav-in">
    <span class="qn-label">第2章</span>
    <a class="qlink" href="#s21">2.1 定态</a>
    <a class="qlink" href="#s22">2.2 无限深阱</a>
    <a class="qlink" href="#s23">2.3 谐振子</a>
    <a class="qlink" href="#s24">2.4 自由粒子</a>
    <a class="qlink" href="#s25">2.5 δ势</a>
    <a class="qlink" href="#s26">2.6 有限深阱</a>
    <span class="qn-label">第3章</span>
    <a class="qlink" href="#s31">3.1 希尔伯特</a>
    <a class="qlink" href="#s32">3.2 厄密算符</a>
    <a class="qlink" href="#s33">3.3 本征函数</a>
    <a class="qlink" href="#s34">3.4 测量</a>
    <a class="qlink" href="#s35">3.5 不确定</a>
    <a class="qlink" href="#s36">3.6 Dirac</a>
  </div>
</nav>

<main class="page">
<div class="intro panel">
  <p class="eyebrow">How to Read</p>
  <h2>读法：先抓“方程”，再抓“边界”，最后抓“测量”</h2>
  <p>第2章的每一节都遵循同一个流程：<b>写薛定谔方程 → 分区域解 → 用边界条件定常数 → 归一化 → 讨论能谱</b>。第3章则把“波函数”抽象成矢量，把“测量”抽象成投影。下面每节都按这个顺序展开；遇到“显然”的地方，会把中间一步补出来。</p>
  <div class="notation"><b>符号约定：</b>\(\hbar=h/(2\pi)\)；\(\psi(x)\) 是定态空间部分，\(\Psi(x,t)\) 是含时波函数；\(\hat H\) 是哈密顿算符；\(\hat p=-i\hbar\partial_x\)。</div>
</div>

__S21__
__S22__
__S23__
__S24__
__S25__
__S26__
__S31__
__S32__
__S33__
__S34__
__S35__
__S36__

<section class="deriv-sec" id="checklist">
  <div class="sec-head"><div class="sec-num">✓</div><div><h2>推导检查清单</h2><span class="src-tag">做完每一题后逐项检查</span></div></div>
  <div class="checklist"><ol>
    <li>边界条件用完了吗？\(\psi\) 和 \(\psi'\) 在拐点处该怎么接？</li>
    <li>归一化常数是模长还是带相位？</li>
    <li>能级下标 \(n\) 是从 0 还是 1 开始？</li>
    <li>结果的量纲对吗？\(\hbar\omega\) 是能量。 </li>
    <li>取极端极限（\(a\to\infty\)、\(V_0\to\infty\)、\(T\to0\) 等）是否回到已知结果？</li>
    <li>算符是否厄密？测量概率是否归一？</li>
    <li>对易子顺序和符号是否正确？</li>
    <li>展开系数 \(c_n\) 是复数还是模平方？</li>
  </ol></div>
</section>
</main>

<footer class="foot">
  <span>量子力学 第2–3章 · 详细推导附册</span>
  <span><a href="qm_ch1_3_review_handout.html">返回90分钟讲义</a> · <a href="outline_qm.html">返回提纲</a></span>
</footer>
</body>
</html>
'''

sections = {}

sections["S21"] = sec(
    "s21", "2.1", "定态：分离变量为什么可行", "教材 §2.1；课件 3-1、2-1", r'''
<p>设 \(V=V(x)\) 不显含时间。令</p>
\[
  \Psi(x,t)=\psi(x)T(t).
\]
<p>代入 TDSE：</p>
\[
  i\hbar\psi T' = T\left[-\frac{\hbar^2}{2m}\psi''+V\psi\right].
\]
<p>两边除以 \(\psi T\)：</p>
\[
  i\hbar\frac{T'}{T}
  =\frac{-\frac{\hbar^2}{2m}\psi''+V\psi}{\psi}.
\]
<p>左边只依赖 \(t\)，右边只依赖 \(x\)，所以两边必为同一个常数，记为 \(E\)：</p>
\[
  i\hbar\frac{T'}{T}=E
  \quad\Longrightarrow\quad
  T(t)=e^{-iEt/\hbar}.
\]
\[
  -\frac{\hbar^2}{2m}\psi''+V\psi=E\psi
  \quad\Longrightarrow\quad
  \hat H\psi=E\psi.
\]
<p>因此，<b>定态就是哈密顿量的本征态</b>；\(E\) 是这个态的能量本征值。概率密度</p>
\[
  |\Psi|^2=|\psi|^2|e^{-iEt/\hbar}|^2=|\psi|^2
\]
<p>不随时间变化，所以叫“定态”，不是“粒子静止”。</p>
<div class="check"><b>检查：</b>时间因子是相位，不改变模；若 \(V\) 显含时间，不能这样分离。</div>
''')

sections["S22"] = sec(
    "s22", "2.2", "无限深方势阱：从边界条件到能级", "教材 §2.2；课件 3-2", r'''
<p>势场：</p>
\[
  V(x)=\begin{cases}0,&0\lt x\lt a,\\\infty,&\text{其他}.\end{cases}
\]
<p><b>① 势阱外</b>：\(V=\infty\)，波函数必须为零；\(x=0,a\) 处连续条件给出</p>
\[
  \psi(0)=\psi(a)=0.
\]
<p><b>② 势阱内</b>：</p>
\[
  -\frac{\hbar^2}{2m}\psi''=E\psi
  \quad\Longrightarrow\quad
  \psi''=-k^2\psi,
  \qquad
  k^2=\frac{2mE}{\hbar^2}.
\]
<p>通解：</p>
\[
  \psi(x)=A\sin kx+B\cos kx.
\]
<p>\(\psi(0)=0\Rightarrow B=0\)；\(\psi(a)=0\Rightarrow \sin ka=0\)：</p>
\[
  ka=n\pi,\quad n=1,2,3,\dots
\]
<p>\(n=0\) 给出零波函数，舍去。因此</p>
\[
  E_n=\frac{\hbar^2k^2}{2m}
  =\boxed{\frac{n^2\pi^2\hbar^2}{2ma^2}}.
\]
<p><b>③ 归一化：</b></p>
\[
  1=A^2\int_0^a\sin^2\frac{n\pi x}{a}dx
  =A^2\frac a2
  \quad\Longrightarrow\quad
  A=\sqrt{\frac2a}.
\]
<p>取正实数相位：</p>
\[
  \boxed{\psi_n(x)=\sqrt{\frac2a}\sin\frac{n\pi x}{a}}.
\]
<p><b>④ 性质：</b>相邻能级差 \(\propto (2n+1)\)；\(\psi_n\) 有 \(n-1\) 个内部节点；它们正交归一；任意初态可展开</p>
\[
  \Psi(x,0)=\sum_nc_n\psi_n(x),\qquad
  c_n=\int_0^a\psi_n^*(x)\Psi(x,0)dx.
\]
<p>含时演化只需给每个分项加相位 \(e^{-iE_nt/\hbar}\)。</p>
<div class="check"><b>检查：</b>\(a\) 增大能级变密；\(n=1\) 无节点；边界处波函数为零；\(\int|\psi_n|^2=1\)。</div>
''')

sections["S23"] = sec(
    "s23", "2.3", "谐振子：升降算符与零点能", "教材 §2.3；课件 3-3", r'''
<p>势场 \(V=\frac12m\omega^2x^2\)，定态方程：</p>
\[
  \frac{p^2}{2m}+\frac12m\omega^2x^2=E\psi
  \quad\Longrightarrow\quad
  \left[-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}+\frac12m\omega^2x^2\right]\psi=E\psi.
\]
<p><b>① 定义升降算符：</b></p>
\[
  a=\sqrt{\frac{m\omega}{2\hbar}}
  \left(x+\frac{i}{m\omega}p\right),
  \qquad
  a^\dagger=\sqrt{\frac{m\omega}{2\hbar}}
  \left(x-\frac{i}{m\omega}p\right).
\]
<p>利用 \([x,p]=i\hbar\)，可得</p>
\[
  [a,a^\dagger]=1,
  \qquad
  \hat H=\hbar\omega\left(a^\dagger a+\frac12\right).
\]
<p><b>② 能谱：</b>令 \(N=a^\dagger a\)，它的本征值是非负整数 \(n\)。因此</p>
\[
  \boxed{E_n=\left(n+\frac12\right)\hbar\omega},\quad n=0,1,2,\dots
\]
<p>基态 \(a\psi_0=0\)，解一阶方程：</p>
\[
  \frac{m\omega}{2\hbar}
  \left(x+\frac{\hbar}{m\omega}\frac{d}{dx}\right)\psi_0=0
  \quad\Longrightarrow\quad
  \psi_0(x)=\left(\frac{m\omega}{\pi\hbar}\right)^{1/4}
  e^{-m\omega x^2/(2\hbar)}.
\]
<p>激发态由 \(a^\dagger\) 逐次作用：</p>
\[
  \psi_n=\frac{(a^\dagger)^n}{\sqrt{n!}}\psi_0,
  \qquad
  E_n=\left(n+\frac12\right)\hbar\omega.
\]
<p>这给出零点能 \(\frac12\hbar\omega\)：即使 \(n=0\)，粒子也不能静止在势底，因为那会同时确定 \(x\) 和 \(p\)，违反不确定原理。</p>
<p><b>③ 常用矩阵元：</b></p>
\[
  a\psi_n=\sqrt n\psi_{n-1},\qquad
  a^\dagger\psi_n=\sqrt{n+1}\psi_{n+1},
\]
\[
  x=\sqrt{\frac{\hbar}{2m\omega}}(a+a^\dagger),\qquad
  p=i\sqrt{\frac{m\omega\hbar}{2}}(a^\dagger-a).
\]
<p>由这些可得</p>
\[
  \langle x^2\rangle_n=\left(n+\frac12\right)\frac{\hbar}{m\omega},
  \qquad
  \langle p^2\rangle_n=\left(n+\frac12\right)m\hbar\omega,
\]
\[
  \langle V\rangle_n=\frac12E_n,\qquad
  \langle T\rangle_n=\frac12E_n.
\]
<div class="check"><b>检查：</b>能级等间距；\(E_0\gt0\)；\(n=0\) 时 \(x^2,p^2\) 的乘积给 \(\hbar/2\)；经典极限 \(n\gg1\) 时相对能级间距变小。</div>
''')

sections["S24"] = sec(
    "s24", "2.4", "自由粒子：平面波、波包与色散", "教材 §2.4；课件 3-4", r'''
<p>自由粒子 \(V=0\)。分离变量后：</p>
\[
  -\frac{\hbar^2}{2m}\psi''=E\psi
  \quad\Longrightarrow\quad
  \psi(x)=Ae^{ikx}+Be^{-ikx},\quad
  k=\sqrt{\frac{2mE}{\hbar^2}}.
\]
<p>取向右平面波 \(Ae^{ikx}\)：</p>
\[
  E_k=\frac{\hbar^2k^2}{2m},
  \qquad
  p=\hbar k
  \quad(\hat p e^{ikx}=\hbar k e^{ikx}).
\]
<p>但 \(|Ae^{ikx}|^2=|A|^2\)，在全空间积分发散，<b>平面波不能归一</b>。真实自由粒子用波包表示：</p>
\[
  \Psi(x,t)=\frac{1}{\sqrt{2\pi\hbar}}
  \int\Phi(p)e^{i(px-E_pt)/\hbar}dp,
  \qquad
  E_p=\frac{p^2}{2m}.
\]
<p>相速度 \(v_{\rm ph}=E/p=p/(2m)\)，群速度</p>
\[
  v_g=\frac{dE}{dp}=\frac{p}{m}=v_{\rm classical}.
\]
<p>波包宽度与动量宽度满足不确定原理：要局域在空间，就要用不同 \(k\) 叠加。</p>
<div class="check"><b>检查：</b>自由粒子能谱连续，不是离散 \(E_n\)；平面波不是平方可积态；群速度等于经典速度。</div>
''')

sections["S25"] = sec(
    "s25", "2.5", "δ 势：束缚态与散射", "教材 §2.5；课件 3-5", r'''
<p>取吸引 δ 势</p>
\[
  V(x)=-\alpha\delta(x),\qquad \alpha>0.
\]
<p><b>① 束缚态</b> \(E\lt0\)：令 \(\kappa=\sqrt{-2mE}/\hbar\)，在 \(x\ne0\) 处</p>
\[
  \psi=Ae^{-\kappa|x|}.
\]
<p>在 \(x=0\) 附近的定态方程：</p>
\[
  -\frac{\hbar^2}{2m}\psi''-\alpha\delta(x)\psi=E\psi.
\]
<p>从 \(-\epsilon\) 到 \(+\epsilon\) 积分并令 \(\epsilon\to0\)：</p>
\[
  -\frac{\hbar^2}{2m}[\psi'(0+)-\psi'(0-)]-\alpha\psi(0)=0.
\]
<p>由 \(Ae^{-\kappa|x|}\) 得 \(\psi'(0+)-\psi'(0-)=-2\kappa A\)，所以</p>
\[
  \frac{\hbar^2}{m}\kappa A-\alpha A=0
  \quad\Longrightarrow\quad
  \boxed{\kappa=\frac{m\alpha}{\hbar^2}}.
\]
<p>因此唯一束缚态：</p>
\[
  \boxed{E=-\frac{\hbar^2\kappa^2}{2m}
  =-\frac{m\alpha^2}{2\hbar^2}},
  \qquad
  \psi(x)=\sqrt{\kappa}e^{-\kappa|x|}.
\]
<p>一维吸引 δ 势只有一个束缚态；束缚波函数在原点连续，但导数有跳变。</p>
<p><b>② 散射</b> \(E>0\)：左右两侧用入射、反射、透射平面波 \(e^{ikx},e^{-ikx},e^{ikx}\)；匹配 \(\psi\) 连续、\(\psi'\) 跳变，可得透射率</p>
\[
  T=\frac{1}{1+\dfrac{m\alpha^2}{2\hbar^2E}},
  \qquad
  R=\frac{\dfrac{m\alpha^2}{2\hbar^2E}}
  {1+\dfrac{m\alpha^2}{2\hbar^2E}},
\]
\[
  T+R=1.
\]
<p>注意：δ 势的散射只依赖 \(m\alpha^2/E\)，吸引和排斥的散射率相同（非相对论、一维）。</p>
<div class="check"><b>检查：</b>\(E\lt0\) 只有一个束缚态；\(\psi\) 连续、导数不连续；\(E\to\infty\) 时 \(T\to1\)。</div>
''')

sections["S26"] = sec(
    "s26", "2.6", "有限深方势阱：超越方程与束缚态个数", "教材 §2.6；课件 3-6", r'''
<p>取宽 \(2a\)、深 \(V_0\) 的对称有限深阱：</p>
\[
  V(x)=\begin{cases}-V_0,&|x|\lt a,\\0,&|x|\gt a.\end{cases}
\]
<p>束缚态 \(E\lt0\)。令</p>
\[
  k=\frac{\sqrt{2m(E+V_0)}}{\hbar},
  \qquad
  \kappa=\frac{\sqrt{-2mE}}{\hbar}.
\]
<p>势阱内解为 \(\sin kx\) 或 \(\cos kx\)，势阱外为 \(e^{-\kappa|x|}\)。利用对称性分偶、奇两类。</p>
<p><b>偶态</b>：\(\psi(-x)=\psi(x)\)。匹配 \(\psi\) 与 \(\psi'\) 在 \(x=a\)：</p>
\[
  \boxed{\kappa=k\tan(ka)}.
\]
<p><b>奇态</b>：\(\psi(-x)=-\psi(x)\)。匹配得到</p>
\[
  \boxed{\kappa=-k\cot(ka)}.
\]
<p>两式都不能解析求解，需要图解法或数值；但它告诉你有多少束缚态：</p>
<ul>
  <li>无论 \(V_0>0\) 多小，一维对称有限阱至少有一个偶束缚态；</li>
  <li>阱越深、越宽，束缚态越多；</li>
  <li>当 \(V_0\to\infty\) 时，\(\kappa\to\infty\)，回到无限深势阱的 \(k=n\pi/(2a)\)。</li>
</ul>
<p>求解数值时，通常令 \(z=ka\)、\(z_0=\sqrt{2mV_0a^2}/\hbar\)，则</p>
\[
  \kappa a=\sqrt{z_0^2-z^2}.
\]
<p>偶态方程化为 \(\sqrt{z_0^2-z^2}=z\tan z\)，奇态为 \(\sqrt{z_0^2-z^2}=-z\cot z\)，只在 \(0\lt z\lt z_0\) 内找根。</p>
<div class="check"><b>检查：</b>\(V_0\to\infty\) 回到无限深阱；\(V_0\) 越小束缚态越少；一维至少一个束缚态；匹配点 \(\psi\) 和 \(\psi'\) 都连续。</div>
''')

sections["S31"] = sec(
    "s31", "3.1", "希尔伯特空间与 Dirac 符号", "教材 §3.1、§3.6；课件 4-1、4-6", r'''
<p>量子力学的态是复线性空间中的矢量 \(|\psi\rangle\)。内积 \(\langle\phi|\psi\rangle\) 满足</p>
\[
  \langle\phi|\psi\rangle=\langle\psi|\phi\rangle^*,
  \qquad
  \|\psi\|^2=\langle\psi|\psi\rangle\ge0.
\]
<p>一组正交归一基 \(\{|e_n\rangle\}\)：</p>
\[
  \langle e_m|e_n\rangle=\delta_{mn},
  \qquad
  \sum_n|e_n\rangle\langle e_n|=1
  \quad\text{（完备性）}.
\]
<p>任意态可展开：</p>
\[
  |\psi\rangle=\sum_nc_n|e_n\rangle,
  \qquad
  c_n=\langle e_n|\psi\rangle.
\]
<p>位置表象：\(|x\rangle\) 是位置本征态，\(\psi(x)=\langle x|\psi\rangle\)；动量表象：\(\phi(p)=\langle p|\psi\rangle\)。它们是同一个态的两种“坐标”。</p>
<div class="check"><b>检查：</b>完备性中的 \(1\) 是单位算符；概率振幅是内积；归一化是 \(\langle\psi|\psi\rangle=1\)。</div>
''')

sections["S32"] = sec(
    "s32", "3.2", "厄密算符：实本征值、正交性与完备性", "教材 §3.2；课件 4-2", r'''
<p>厄密算符定义：</p>
\[
  \langle f|\hat Qg\rangle=\langle\hat Qf|g\rangle.
\]
<p><b>① 本征值实数：</b>设 \(\hat Q|q\rangle=q|q\rangle\)。则</p>
\[
  q\langle q|q\rangle
  =\langle q|\hat Q|q\rangle
  =\langle\hat Qq|q\rangle
  =q\langle q|q\rangle.
\]
<p>因为 \(q^*\) 与 \(q\) 是共轭，\(\langle q|q\rangle\gt0\)，所以 \(q=q^*\)。</p>
<p>规范地：\(\langle q|\hat Q|q\rangle=\langle\hat Qq|q\rangle=\langle q|\hat Q|q\rangle^*\)，所以该期望为实数；强形式用本征方程推出 \(q=q^*\)。</p>
<p><b>② 不同本征值的本征态正交：</b>设 \(Q|m\rangle=q_m|m\rangle,Q|n\rangle=q_n|n\rangle\)，利用厄密性：</p>
\[
  q_n\langle m|n\rangle
  =\langle m|Q|n\rangle
  =\langle Qm|n\rangle
  =q_m\langle m|n\rangle.
\]
<p>若 \(q_m\ne q_n\)，则 \((q_n-q_m)\langle m|n\rangle=0\)，所以 \(\langle m|n\rangle=0\)。</p>
<p><b>③ 完备性：</b>物理上可观测量的本征态构成完备基；有简并时，在简并子空间内可重新选一组正交基（Gram–Schmidt）。连续谱时把 \(\delta_{mn}\) 换成 \(\delta(q-q')\)。</p>
<div class="check"><b>检查：</b>厄密 ≠ 酉；简并时不要直接声称“任意两个本征函数都正交”；连续谱用 δ 归一。</div>
''')

sections["S33"] = sec(
    "s33", "3.3", "本征函数、谱分解与简并", "教材 §3.3；课件 4-3", r'''
<p>算符本征方程：</p>
\[
  \hat Q|q_n\rangle=q_n|q_n\rangle.
\]
<p>若本征值有简并，同一个 \(q\) 对应多个独立本征态；可以在简并子空间里选一组正交归一基。此时</p>
\[
  \sum_n|q_n\rangle\langle q_n|=1
\]
<p>中的 \(n\) 要包含所有简并态。</p>
<p>若两个厄密算符对易，\([\hat A,\hat B]=0\)，则它们可以有共同本征基。直观理解：对易时先测 A 再测 B 与先测 B 再测 A 的结果相同，因此可以同时确定。</p>
<p>可用“好量子数”的思想：如果有简并，找一个与 \(H\) 和微扰都对易的算符 \(A\)，用 \(A\) 的本征值来标记简并态，能把问题分块。</p>
<div class="check"><b>检查：</b>本征函数必须满足边界条件；简并度计入完备性；连续谱和离散谱要分开处理。</div>
''')

sections["S34"] = sec(
    "s34", "3.4", "广义统计诠释：展开、概率与坍缩", "教材 §3.4；课件 4-4", r'''
<p>把态按可观测量的本征基展开：</p>
\[
  |\psi\rangle=\sum_nc_n|q_n\rangle,
  \qquad
  c_n=\langle q_n|\psi\rangle.
\]
<p>测量 \(Q\)，得到 \(q_n\) 的概率为</p>
\[
  \boxed{P(q_n)=|c_n|^2}.
\]
<p>归一化：\(\sum_n|c_n|^2=1\)。期望：</p>
\[
  \langle Q\rangle
  =\langle\psi|\hat Q|\psi\rangle
  =\sum_nq_n|c_n|^2.
\]
<p>证明：把展开代入并用 \(\langle q_m|q_n\rangle=\delta_{mn}\)。</p>
<p>测量后，态坍缩到对应本征子空间。非简并：\(|\psi\rangle\to|q_n\rangle\)；简并：投影到该本征值的子空间，再归一化.</p>
<p>若测量的是连续谱，例如位置，\(P(a\lt x\lt b)=\int_a^b|\psi(x)|^2dx\)，单点概率为零。</p>
<div class="check"><b>检查：</b>\(c_n\) 是复数概率幅，概率是模平方；测量后重新归一；简并时不要硬选一个本征态。</div>
''')

sections["S35"] = sec(
    "s35", "3.5", "对易子与不确定原理", "教材 §3.5；课件 4-5", r'''
<p>对易子：</p>
\[
  [\hat A,\hat B]=\hat A\hat B-\hat B\hat A,
  \qquad
  [\hat x,\hat p]=i\hbar.
\]
<p>对任意两个厄密算符，令 \(\hat A=\hat A_0+\langle A\rangle\) 等，Cauchy–Schwarz 给出</p>
\[
  \sigma_A^2\sigma_B^2
  \ge\left|\langle\hat A_0\hat B_0\rangle\right|^2
  \ge\frac14\left|\langle[\hat A,\hat B]\rangle\right|^2.
\]
<p>所以</p>
\[
  \boxed{\sigma_A\sigma_B\ge
  \frac12\left|\langle[\hat A,\hat B]\rangle\right|}.
\]
<p>取 \(\hat A=x,\hat B=p\)：</p>
\[
  \sigma_x\sigma_p\ge\frac{\hbar}{2}.
\]
<p>若 \([A,B]=0\)，可同时对角化，两个可观测量可以同时有确定值；若不对易，一般不能同时确定。注意“不能同时确定”不是“不能测量”。</p>
<div class="check"><b>检查：</b>右侧是对易子的期望值，不是把对易子当成数；\(\sigma^2=\langle A^2\rangle-\langle A\rangle^2\)。</div>
''')

sections["S36"] = sec(
    "s36", "3.6", "Dirac 符号：把线性代数写成物理", "教材 §3.6；课件 4-6", r'''
<p>几个基本对象：</p>
\[
  |\psi\rangle,\quad \langle\psi|,\quad
  \langle\phi|\psi\rangle,\quad
  |\phi\rangle\langle\psi|.
\]
<p>算符作用在 ket 上：\(\hat Q|\psi\rangle\)；在 bra 上 \(\langle\psi|\hat Q^\dagger\)。厄密算符满足 \(\hat Q^\dagger=\hat Q\)。</p>
<p>单位算符：</p>
\[
  \sum_n|n\rangle\langle n|=1.
\]
<p>矩阵元：</p>
\[
  Q_{mn}=\langle m|\hat Q|n\rangle.
\]
<p>投影算符 \(P_n=|n\rangle\langle n|\) 把态投影到本征态；测量概率</p>
\[
  P(q_n)=\langle\psi|P_n|\psi\rangle=|\langle n|\psi\rangle|^2.
\]
<p>位置表象波函数就是 \(\psi(x)=\langle x|\psi\rangle\)；动量表象 \(\phi(p)=\langle p|\psi\rangle\)。这样写的好处是：表象换了，物理不变。</p>
<div class="check"><b>检查：</b>\(\langle\psi|\hat Q|\psi\rangle\) 是数；\(\hat Q|\psi\rangle\) 是态；两者别混。</div>
''')

body = body.replace("__S21__", sections["S21"]).replace("__S22__", sections["S22"]).replace("__S23__", sections["S23"]).replace("__S24__", sections["S24"]).replace("__S25__", sections["S25"]).replace("__S26__", sections["S26"]).replace("__S31__", sections["S31"]).replace("__S32__", sections["S32"]).replace("__S33__", sections["S33"]).replace("__S34__", sections["S34"]).replace("__S35__", sections["S35"]).replace("__S36__", sections["S36"])

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 第2–3章 · 详细推导附册</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学第2–3章详细推导附册：定态、无限深势阱、谐振子、自由粒子、δ势、有限深势阱、形式理论与测量。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .deriv-sec { scroll-margin-top: 78px; margin: 26px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#eef4ff; color:#315d8a; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.22rem; }
  .src-tag { display:inline-block; margin-top:4px; font-size:.78rem; color:#6b7f92; }
  .proof { margin:10px 0; padding:11px 14px; background:#fbfdff; border:1px solid #d8e5f2; border-radius:9px; }
  .check { margin:10px 0; padding:9px 12px; border-radius:9px; background:#effaf4; border:1px solid #cde9db; color:#285f4b; font-size:.9rem; }
  .checklist ol { margin:6px 0 0; padding-left:22px; }
  .qfig { display:none; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
