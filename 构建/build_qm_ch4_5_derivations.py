# -*- coding: utf-8 -*-
"""Build the detailed derivation supplement for QM chapters 4-5."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_ch4_5_derivations.html"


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
  <div class="sec-head"><div class="sec-num">{num}</div><div><h2>{title}</h2><span class="src-tag">来源：{source}</span></div></div>
  {body}
</section>'''


body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>第4–5章 详细推导附册</span>
    </div>
    <p class="kicker">Quantum Mechanics · Chapters 4–5 · Detailed Derivations</p>
    <h1>量子力学 第4–5章 · 详细推导附册</h1>
    <p class="sub">配合《第4–5章 90分钟复习讲义》使用。第4章：球坐标、氢原子、角动量、自旋与角动量合成；第5章：两体约化、全同粒子、原子、固体与量子统计。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="qm_ch4_5_review_handout.html">← 返回90分钟讲义</a>
      <a class="btn btn-ghost" href="outline_qm.html">量子力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
    <div class="hero-meta"><span>第4–5章</span><span>逐节推导</span><span>学生自学版</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="推导导航">
  <div class="quicknav-in">
    <span class="qn-label">第4章</span>
    <a class="qlink" href="#s41">4.1 球坐标</a>
    <a class="qlink" href="#s42">4.2 氢原子</a>
    <a class="qlink" href="#s43">4.3 角动量</a>
    <a class="qlink" href="#s44">4.4 自旋</a>
    <span class="qn-label">第5章</span>
    <a class="qlink" href="#s51">5.1 全同粒子</a>
    <a class="qlink" href="#s52">5.2 原子</a>
    <a class="qlink" href="#s53">5.3 固体</a>
    <a class="qlink" href="#s54">5.4 量子统计</a>
    <a class="qlink" href="#checklist">检查清单</a>
  </div>
</nav>

<main class="page">
<div class="intro panel">
  <p class="eyebrow">How to Read</p>
  <h2>第4章抓“角动量”，第5章抓“对称性”</h2>
  <p>第4章的所有结构都围绕 \(L^2,L_z\)：球谐函数是它们的本征函数，氢原子的 \(l,m\) 是它们的好量子数，自旋是同一套角动量代数的内禀版本。第5章的一切从交换对称性出发：全同粒子波函数只能对称或反对称，由此得到 Pauli 原理、交换力、费米面和原子壳层。</p>
</div>

__S41__
__S42__
__S43__
__S44__
__S51__
__S52__
__S53__
__S54__

<section class="deriv-sec" id="checklist">
  <div class="sec-head"><div class="sec-num">✓</div><div><h2>推导检查清单</h2><span class="src-tag">做完每题逐项检查</span></div></div>
  <div class="checklist"><ol>
    <li>球谐函数的 \(l,m\) 范围写对了吗？\(l=0,\dots,n-1\)，\(m=-l,\dots,l\)。</li>
    <li>径向节点数是不是 \(n-l-1\)？</li>
    <li>\(L^2\) 本征值是 \(\hbar^2l(l+1)\)，不是 \(\hbar^2l^2\)。</li>
    <li>\(L_\pm\) 的系数带根号，升 \(m\) 和降 \(m\) 的系数对称吗？</li>
    <li>自旋 \(1/2\) 的 \(S_z\) 本征值只有 \(\pm\hbar/2\)。</li>
    <li>全同费米子的总波函数反对称；空间与自旋的对称性相反。</li>
    <li>费米气体 \(k_F=(3\pi^2n)^{1/3}\) 中已包含自旋 2。</li>
    <li>FD/BE 分母的 \(+1/-1\) 是否写反？</li>
  </ol></div>
</section>
</main>
<footer class="foot">
  <span>量子力学 第4–5章 · 详细推导附册</span>
  <span><a href="qm_ch4_5_review_handout.html">返回90分钟讲义</a> · <a href="outline_qm.html">返回提纲</a></span>
</footer>
</body>
</html>
'''

sections = {}

sections["S41"] = sec("s41", "4.1", "球坐标下的分离变量", "教材 §4.1；课件 5-1", r'''
<p>球坐标下拉普拉斯算符：</p>
\[
  \nabla^2
  =\frac1{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)
  +\frac1{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial}{\partial\theta}\right)
  +\frac1{r^2\sin^2\theta}\frac{\partial^2}{\partial\phi^2}.
\]
<p>对球对称势 \(V=V(r)\)，令</p>
\[
  \psi(r,\theta,\phi)=R(r)Y(\theta,\phi).
\]
<p>代入定态方程，乘以 \(r^2/(RY)\)，把只依赖 \(r\) 的项和只依赖角度的项分开；两边只能等于同一个常数，记为 \(l(l+1)\)：</p>
\[
  -\left[\frac1{\sin\theta}\frac{\partial}{\partial\theta}
  \left(\sin\theta\frac{\partial}{\partial\theta}\right)
  +\frac1{\sin^2\theta}\frac{\partial^2}{\partial\phi^2}\right]Y
  =l(l+1)Y.
\]
<p>这就是角动量平方的本征方程：</p>
\[
  \hat L^2=-\hbar^2\left[\cdots\right],
  \qquad
  \hat L^2Y_{lm}=\hbar^2l(l+1)Y_{lm}.
\]
<p>径向方程变为：</p>
\[
  \left[-\frac{\hbar^2}{2m}\frac1{r^2}\frac{d}{dr}\left(r^2\frac{d}{dr}\right)
  +V(r)+\frac{\hbar^2l(l+1)}{2mr^2}\right]R=ER.
\]
<p>中间 \(l(l+1)\) 项是“离心势”，它把低 \(l\) 与高 \(l\) 分开。</p>
<p>令 \(u(r)=rR(r)\)，径向方程化为</p>
\[
  \boxed{
  -\frac{\hbar^2}{2m}u''+\left[V(r)+\frac{\hbar^2l(l+1)}{2mr^2}\right]u=Eu
  }.
\]
<p>边界条件：\(R\) 在原点有限，所以 \(u(0)=0\)；束缚态要求 \(u\to0\)（\(r\to\infty\)）。</p>
<div class="check"><b>检查：</b>\(u=rR\)，不是 \(R\)；\(V_{eff}\) 多 \(l(l+1)\) 项；\(l\) 是角量子数，不是主量子数。</div>
''')

sections["S42"] = sec("s42", "4.2", "氢原子径向方程与能级", "教材 §4.2；课件 5-2", r'''
<p>Coulomb 势：</p>
\[
  V(r)=-\frac{1}{4\pi\epsilon_0}\frac{e^2}{r}.
\]
<p>束缚态 \(E\lt0\)。令</p>
\[
  \kappa=\frac{\sqrt{-2mE}}{\hbar},
  \qquad
  \rho=\kappa r,
  \qquad
  u(r)=rR(r).
\]
<p>径向方程写成（\(y=u\)）：</p>
\[
  y''=\left[1-\frac{\rho_0}{\rho}
  +\frac{l(l+1)}{\rho^2}\right]y,
\]
<p>其中</p>
\[
  \rho_0=\frac{me^2}{2\pi\epsilon_0\hbar^2\kappa}
  =\frac{2}{\kappa a_0},
  \qquad
  a_0=\frac{4\pi\epsilon_0\hbar^2}{me^2}.
\]
<p><b>渐近行为：</b>\(\rho\to\infty\) 时 \(y''\approx y\)，取衰减解 \(e^{-\rho}\)；\(\rho\to0\) 时离心项为主，取 \(y\sim\rho^{l+1}\)。</p>
<p>于是令</p>
\[
  y(\rho)=e^{-\rho}\rho^{l+1}L(\rho).
\]
<p>代入后要求 \(L\) 为幂级数，且级数必须在有限项截断，否则 \(e^{-\rho}\) 也压不住发散。递推给出截断条件：</p>
\[
  \rho_0=2(l+n_r+1),
  \qquad n_r=0,1,2,\dots
\]
<p>定义主量子数</p>
\[
  \boxed{n=n_r+l+1},
  \qquad
  n=1,2,3,\dots
\]
<p>于是 \(\kappa=1/(na_0)\)，能量为</p>
\[
  \boxed{
  E_n=-\frac{\hbar^2}{2ma_0^2n^2}
  =-\frac{me^4}{2(4\pi\epsilon_0)^2\hbar^2n^2}
  =-\frac{13.6\,\mathrm{eV}}{n^2}
  }.
\]
<p>径向解用缔合 Laguerre 多项式：</p>
\[
  R_{nl}(r)=N_{nl}
  e^{-r/(na_0)}
  \left(\frac{2r}{na_0}\right)^l
  L_{n-l-1}^{2l+1}\left(\frac{2r}{na_0}\right).
\]
<p>基态：</p>
\[
  \psi_{100}(r)=\frac{1}{\sqrt{\pi a_0^3}}e^{-r/a_0},
  \qquad E_1=-13.6\,\mathrm{eV}.
\]
<p>氢原子的量子数：</p>
\[
  n=1,2,\dots;\qquad
  l=0,1,\dots,n-1;\qquad
  m=-l,\dots,l.
\]
<p>不计自旋的简并度：</p>
\[
  \sum_{l=0}^{n-1}(2l+1)=n^2;
\]
<p>计自旋 2 后为 \(2n^2\)。径向节点数 \(n-l-1\)。</p>
<div class="check"><b>检查：</b>\(n\) 从 1；\(l\lt n\)；\(m\) 从 \(-l\) 到 \(l\)；\(E_n\) 只依赖 \(n\)，这是 Coulomb 势的特殊性。</div>
''')

sections["S43"] = sec("s43", "4.3", "角动量代数：从对易关系推出量子化", "教材 §4.3；课件 5-3", r'''
<p>定义 \(\mathbf L=\mathbf r\times\mathbf p\)。利用 \([x_i,p_j]=i\hbar\delta_{ij}\) 展开：</p>
\[
  \boxed{[L_i,L_j]=i\hbar\epsilon_{ijk}L_k}.
\]
<p>由此可得</p>
\[
  [L^2,L_z]=0,\qquad [L^2,L_x]=[L^2,L_y]=0.
\]
<p>所以可以选 \(L^2,L_z\) 的共同本征态 \(|l,m\rangle\)：</p>
\[
  L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle,
  \qquad
  L_z|l,m\rangle=\hbar m|l,m\rangle.
\]
<p><b>升降算符：</b></p>
\[
  L_\pm=L_x\pm iL_y.
\]
<p>由对易关系：</p>
\[
  [L_z,L_\pm]=\pm\hbar L_\pm,
  \qquad
  [L^2,L_\pm]=0.
\]
<p>因此 \(L_\pm|l,m\rangle\) 的 \(L_z\) 本征值是 \(\hbar(m\pm1)\)，即把 \(m\) 升降 1：</p>
\[
  L_\pm|l,m\rangle
  =\hbar\sqrt{(l\mp m)(l\pm m+1)}|l,m\pm1\rangle.
\]
<p>因为 \(L^2\) 固定、\(L_z\) 本征值不能无限增长，必然存在最高态 \(m_{\max}\) 满足 \(L_+|l,m_{\max}\rangle=0\)，以及最低态。由系数为零的条件得到</p>
\[
  m_{\max}=l,\qquad m_{\min}=-l,
  \qquad l=0,\frac12,1,\frac32,\dots
\]
<p>轨道角动量只取整数 \(l\)；自旋可以取半整数。\(m\) 的取值 \(m=-l,-l+1,\dots,l\)，共 \(2l+1\) 个。</p>
<p>与球谐函数的关系：</p>
\[
  \langle\theta,\phi|l,m\rangle=Y_{lm}(\theta,\phi),
\]
\[
  L^2Y_{lm}=\hbar^2l(l+1)Y_{lm},\qquad
  L_zY_{lm}=\hbar mY_{lm}.
\]
<p>低阶球谐函数：</p>
\[
  Y_{00}=\frac{1}{\sqrt{4\pi}},\quad
  Y_{10}=\sqrt{\frac3{4\pi}}\cos\theta,\quad
  Y_{1,\pm1}=\mp\sqrt{\frac3{8\pi}}\sin\theta e^{\pm i\phi}.
\]
<div class="check"><b>检查：</b>\(L^2\) 本征值是 \(l(l+1)\)，不是 \(l^2\)；\(L_\pm\) 系数带根号；\(l\) 的边界来自 \(L_\pm\) 作用到最高/最低态为零。</div>
''')

sections["S44"] = sec("s44", "4.4", "自旋 1/2、Pauli 矩阵与角动量合成", "教材 §4.4；课件 5-4", r'''
<p>自旋是内禀角动量，满足与轨道角动量同样的对易关系：</p>
\[
  [S_i,S_j]=i\hbar\epsilon_{ijk}S_k,
  \qquad
  S^2|s,m_s\rangle=\hbar^2s(s+1)|s,m_s\rangle.
\]
<p>电子 \(s=1/2\)，\(m_s=\pm1/2\)。取 \(S_z\) 基底：</p>
\[
  |\uparrow\rangle=\chi_+=\binom10,\qquad
  |\downarrow\rangle=\chi_-=\binom01.
\]
<p>Pauli 矩阵：</p>
\[
  \sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
  \sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
  \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\]
\[
  S_i=\frac\hbar2\sigma_i.
\]
<p>测量：</p>
\[
  P(S_z=\pm\hbar/2)=|a|^2,|b|^2
  \quad(\chi=\binom ab);
\]
\[
  P(S_x=\pm\hbar/2)=\frac12|a\pm b|^2.
\]
<p><b>磁场：</b>磁矩 \(\boldsymbol\mu=\gamma\mathbf S\)，\(H=-\boldsymbol\mu\cdot\mathbf B=-\gamma B S_z\)。能级 \(E_\pm=\mp\gamma B\hbar/2\)；两能级间隔 \(|\gamma|\hbar B\)；自旋绕 \(z\) 以 \(\omega=\gamma B\) 进动。</p>
<p><b>SG 实验：</b>非均匀磁场对磁矩施加净力 \(F_z\propto S_z\)，束流分成 \(2s+1=2\) 束，证明自旋空间是二维的。</p>
<p><b>角动量合成：</b>两个自旋 \(1/2\)：</p>
\[
  \frac12\otimes\frac12=1\oplus0.
\]
<p>三重态（\(s=1\)）：</p>
\[
  |1,1\rangle=|\uparrow\uparrow\rangle,\quad
  |1,0\rangle=\frac{|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle}{\sqrt2},\quad
  |1,-1\rangle=|\downarrow\downarrow\rangle.
\]
<p>单态（\(s=0\)）：</p>
\[
  |0,0\rangle=\frac{|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle}{\sqrt2}.
\]
<p>一般地，角动量相加 \(j=j_1+j_2,\dots,|j_1-j_2|\)；CG 系数给出合成基与直积基的变换。</p>
<div class="check"><b>检查：</b>\(S_z\) 只有 \(\pm\hbar/2\)；\([S_x,S_y]=i\hbar S_z\)；三重态对称、单态反对称；电子 \(\gamma\lt0\) 时进动方向注意。</div>
''')

sections["S51"] = sec("s51", "5.1", "两体约化与全同 particle 交换", "教材 §5.1；课件 6-1", r'''
<p>两体哈密顿量：</p>
\[
  H=-\frac{\hbar^2}{2m_1}\nabla_1^2
  -\frac{\hbar^2}{2m_2}\nabla_2^2
  +V(\mathbf r_1,\mathbf r_2).
\]
<p>若 \(V=V(\mathbf r_1-\mathbf r_2)\)，令</p>
\[
  \mathbf R=\frac{m_1\mathbf r_1+m_2\mathbf r_2}{M},
  \qquad
  \mathbf r=\mathbf r_1-\mathbf r_2,
  \qquad
  M=m_1+m_2,
\]
<p>可得</p>
\[
  H=H_{\rm CM}+H_{\rm rel},
  \qquad
  H_{\rm rel}=-\frac{\hbar^2}{2\mu}\nabla_r^2+V(\mathbf r),
  \qquad
  \mu=\frac{m_1m_2}{m_1+m_2}.
\]
<p><b>交换算符</b> \(P\)：\(P\psi(1,2)=\psi(2,1)\)。\(P^2=1\)，且 \(P\) 与 \(H\) 对易，所以全同粒子态可以按 \(P\) 的本征值分类：</p>
\[
  P\psi=\pm\psi.
\]
<p>玻色子取 \(+\)（对称），费米子取 \(-\)（反对称）。对两个粒子：</p>
\[
  \psi_S=\frac1{\sqrt2}[\psi_a(1)\psi_b(2)+\psi_b(1)\psi_a(2)],
\]
\[
  \psi_A=\frac1{\sqrt2}[\psi_a(1)\psi_b(2)-\psi_b(1)\psi_a(2)].
\]
<p>当 \(a=b\)，\(\psi_A=0\)：两个全同费米子不能占据同一完全单粒子态，这就是 Pauli 原理。</p>
<p><b>交换力：</b>计算空间距离的期望值：</p>
\[
  \langle(x_1-x_2)^2\rangle_\pm
  =\langle(x_1-x_2)^2\rangle_d
  \mp2|\langle a|b\rangle|^2.
\]
<p>带 \(+\) 的空间对称态更靠近，带 \(-\) 的空间反对称态更远离；这就是“交换力”的来源，不是额外的真实力。</p>
<p><b>自旋–统计：</b>自旋整数 → 玻色子；自旋半整数 → 费米子。这是相对论量子场论的结果（RQM 中的自旋统计定理），非相对论里作为假设使用。</p>
<p><b>氦原子：</b>忽略电子排斥时，两个电子各占 \(1s\)，独立粒子能量约 \(-108.8\,\mathrm{eV}\)；实验为 \(-78.975\,\mathrm{eV}\)。排斥能约 \(30\,\mathrm{eV}\)，使能量升高。基态空间波函数对称，所以自旋必须单态。</p>
<div class="check"><b>检查：</b>交换算符不是“交换位置”；\(\psi_A\) 在 \(a=b\) 时为零；费米子基态空间对称时自旋必反对称。</div>
''')

sections["S52"] = sec("s52", "5.2", "原子：氦、壳层与交换能", "教材 §5.2；课件 6-2", r'''
<p>独立粒子模型：每个电子在核的 Coulomb 场中运动，忽略电子–电子排斥。氦两个电子都取 \(1s\)：</p>
\[
  E\approx2\times(-54.4\,\mathrm{eV})=-108.8\,\mathrm{eV}.
\]
<p>实际基态约 \(-78.975\,\mathrm{eV}\)；排斥使能量升高约 \(30\,\mathrm{eV}\)。</p>
<p>考虑自旋后，两个电子的总波函数必须反对称：</p>
\[
  \psi(1,2)=\mathcal A[\phi_a(1)\phi_b(2)].
\]
<p>氦基态两个电子都占据 \(1s\)，空间部分对称，因此自旋部分必须反对称（单态）。空间反对称的自旋三重态属于激发态；这不是“磁力”，而是 Pauli 对称性。</p>
<p>交换能来自电子不可分辨：总能量中多出一项</p>
\[
  \Delta E_{\rm ex}\sim \pm e^2\int\frac{\psi_a^*(1)\psi_b(1)\psi_b^*(2)\psi_a(2)}{r_{12}}d^3r_1d^3r_2,
\]
<p>其符号取决于空间对称性；这正是原子物理中“交换相互作用”的来源。</p>
<p>周期表：Pauli 原理 + 单粒子能级顺序 + 电子间库仑交换 → 壳层结构。不讲成“电子绕核排轨道”；同层电子的排斥与自旋排列决定 Hund 规则。</p>
<div class="check"><b>检查：</b>独立粒子模型值是负的但不够负；实际值更高；基态自旋单态；不能把交换能当成真正的“磁力”。</div>
''')

sections["S53"] = sec("s53", "5.3", "固体：自由电子气与费米面", "教材 §5.3；课件 6-3", r'''
<p>Sommerfeld 模型：金属中的价电子近似为盒子里自由电子气。</p>
<p><b>① 周期边界/盒边界：</b>取周期边界，\(k_x=2\pi n_x/L_x\) 等；每个 \(k\) 态占体积</p>
\[
  \Delta k_x\Delta k_y\Delta k_z=(2\pi)^3/V.
\]
<p>每个 \(k\) 态可放两个自旋；零温下填满费米球 \(k\le k_F\)：</p>
\[
  N=2\frac{V}{(2\pi)^3}\frac{4\pi}{3}k_F^3
  \quad\Longrightarrow\quad
  k_F=(3\pi^2n)^{1/3}.
\]
<p>费米能：</p>
\[
  E_F=\frac{\hbar^2k_F^2}{2m}
  =\frac{\hbar^2}{2m}(3\pi^2n)^{2/3}.
\]
<p>总能量：对 \(k\) 空间积分（每个态 2 个自旋）：</p>
\[
  U=\frac{3}{5}NE_F.
\]
<p>零温压强：</p>
\[
  P=-\frac{\partial U}{\partial V}
  =\frac{2}{3}\frac{U}{V}
  =\frac{2}{5}nE_F.
\]
<p>费米面是 \(k\) 空间中占据与未占据的边界；费米速度 \(v_F=\hbar k_F/m\)。热激发通常只影响 \(E_F\) 附近约 \(kT\) 的电子。</p>
<p><b>② 能带（定性）：</b>周期势中场不再是自由平面波而是 Bloch 波；能谱出现允许带和禁带。自由电子气是 \(V=0\) 的极限；真实金属的热容、电导需费米面附近态密度。</p>
<div class="check"><b>检查：</b>\(k_F\) 公式已含自旋 2；八分之一球用于盒边界（周期边界则用整球但体积元不同，结论相同）；零温压力不从 \(nkT\) 来。</div>
''')

sections["S54"] = sec("s54", "5.4", "量子统计：FD、BE 与经典极限", "教材 §5.4；课件 6-3", r'''
<p>全同粒子统计：</p>
\[
  f_{\rm FD}(\epsilon)=\frac1{e^{(\epsilon-\mu)/kT}+1},
  \qquad
  f_{\rm BE}(\epsilon)=\frac1{e^{(\epsilon-\mu)/kT}-1}.
\]
<p>费米子：每个单粒子态最多一个；玻色子：可多个。化学势：费米子 \(\mu\) 在 \(T\to0\) 趋于 \(E_F\)；玻色子 \(\mu\le0\)（取基态能量为 0），\(T\to T_c\) 时 \(\mu\to0\)。</p>
<p><b>经典极限：</b>当</p>
\[
  e^{(\epsilon-\mu)/kT}\gg1
  \quad\Longleftrightarrow\quad
  n\lambda^3\ll1,
\]
<p>分母中的 \(\pm1\) 可忽略，FD、BE 都回到 Maxwell–Boltzmann 分布。</p>
<p><b>光子：</b>光子数不守恒，\(\mu=0\)，分布为 Planck 型；平均光子数密度 \(\propto T^3\)，能量密度 \(\propto T^4\)。</p>
<p><b>BEC：</b>玻色子理想气体在低温下宏观占据基态；二维自由气体因态密度为常数没有有限温 BEC（详见热统第八章附册）。</p>
<p><b>金属电子：</b>自由电子气在室温下仍高度简并：\(T_F=E_F/k_B\sim10^4\,\mathrm K\)，所以电子热容比经典小。</p>
<div class="check"><b>检查：</b>FD/BE 分母 \(\pm1\) 与粒子统计对应；经典极限看 \(n\lambda^3\ll1\)；光子 \(\mu=0\) 不是“没有化学势”，是数不守恒的结果。</div>
''')

body = body.replace("__S41__", sections["S41"]).replace("__S42__", sections["S42"]).replace("__S43__", sections["S43"]).replace("__S44__", sections["S44"]).replace("__S51__", sections["S51"]).replace("__S52__", sections["S52"]).replace("__S53__", sections["S53"]).replace("__S54__", sections["S54"])

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 第4–5章 · 详细推导附册</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学第4–5章详细推导附册：球坐标与氢原子、角动量、自旋、全同粒子、原子、固体与量子统计。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .deriv-sec { scroll-margin-top: 78px; margin: 26px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#eef4ff; color:#315d8a; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.22rem; }
  .src-tag { display:inline-block; margin-top:4px; font-size:.78rem; color:#6b7f92; }
  .check { margin:10px 0; padding:9px 12px; border-radius:9px; background:#effaf4; border:1px solid #cde9db; color:#285f4b; font-size:.9rem; }
  .checklist ol { margin:6px 0 0; padding-left:22px; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
