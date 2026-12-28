# -*- coding: utf-8 -*-
"""Build the 90-minute QM chapters 4-5 lecture handout."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_ch4_5_review_handout.html"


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
      <span>第4–5章 90分钟复习讲义</span>
    </div>
    <p class="kicker">Quantum Mechanics · Chapters 4–5</p>
    <h1>量子力学 第4–5章 · 90 分钟复习讲义</h1>
    <p class="sub">两节课（2×45 分钟）：第一节课走完“三维空间与自旋”，第二节课走完“全同粒子与量子统计”。每节含教师讲法、关键结论、做题模板、PPT/作业练习与自测。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="qm_ch4_5_derivations.html">第4–5章详细推导</a>
    </div>
    <div class="hero-meta"><span>2 节课</span><span>三维空间 · 自旋 · 全同粒子</span><span>教师讲义 + 学生练习</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="讲义导航">
  <div class="quicknav-in">
    <span class="qn-label">讲义</span>
    <a class="qlink" href="#plan">90 分钟总览</a>
    <a class="qlink" href="#ch4">第4章</a>
    <a class="qlink" href="#ch5">第5章</a>
    <a class="qlink" href="#thread">主线串讲</a>
    <a class="qlink" href="#formulas">公式速查</a>
    <a class="qlink" href="#templates">做题模板</a>
    <a class="qlink" href="#practice">PPT/作业练习</a>
    <a class="qlink" href="#mistakes">易错点</a>
    <a class="qlink" href="#tests">自测</a>
    <a class="qlink" href="#board">板书</a>
  </div>
</nav>

<main class="page">

<section class="guide-sec" id="plan">
  <div class="sec-head"><div class="sec-num">00</div><div><h2>90 分钟总览</h2><p>第一节课：Chapter 4；第二节课：Chapter 5。</p></div></div>
  <div class="callout gold"><b>主线：</b>第4章回答“三维空间里角动量怎么量子化、电子自旋是什么”；第5章回答“两个全同粒子为什么必须对称/反对称，以及这如何决定原子、固体和量子统计”。</div>
  <div class="table-wrap">
  <table class="lesson-table">
    <thead><tr><th>时间</th><th>第一节课：第4章</th><th>第二节课：第5章</th></tr></thead>
    <tbody>
      <tr><td>0–4</td><td>开场：从一维到三维，多了什么？</td><td>开场：全同粒子为什么是一个新原理？</td></tr>
      <tr><td>4–12</td><td>4.1 球坐标分离变量</td><td>5.1 两体约化、交换算符</td></tr>
      <tr><td>12–22</td><td>4.2 氢原子：能级、径向波函数、简并</td><td>5.1 玻色/费米、自旋统计、交换力</td></tr>
      <tr><td>22–30</td><td>4.3 角动量代数、升降算符</td><td>5.2 原子：氦、泡利、交换能</td></tr>
      <tr><td>30–40</td><td>4.4 自旋 1/2、泡利矩阵、SG、进动</td><td>5.3 固体：自由电子气、费米面</td></tr>
      <tr><td>40–43</td><td>4.4.5 角动量合成：三重态/单态</td><td>5.4 量子统计：费米/玻色、经典极限</td></tr>
      <tr><td>43–45</td><td>第4章收束</td><td>三章/章间串讲</td></tr>
    </tbody>
  </table>
  </div>
  <div class="teacher"><b>教师讲法：</b>这两章内容多，不能逐式推导。第一节课要把“球谐函数—氢原子—角动量—自旋”串成一条“角动量”主线；第二节课要把“全同粒子—交换力—费米气体”串成一条“对称性”主线。</div>
</section>

<section class="guide-sec" id="ch4">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>第4章：三维空间中的量子力学</h2><p>关键词：球坐标、氢原子、角动量、自旋。</p></div></div>

  <h3>4.1 球坐标：三维问题的骨架</h3>
  <div class="keybox">
    <p>球对称势 \(V=V(r)\) 时，分离变量：</p>
    \[
      \psi_{nlm}(r,\theta,\phi)=R_{nl}(r)Y_{lm}(\theta,\phi),
    \]
    \[
      \hat L^2Y_{lm}=\hbar^2l(l+1)Y_{lm},
      \qquad
      \hat L_zY_{lm}=\hbar mY_{lm}.
    \]
    <p>径向方程里出现离心势项：</p>
    \[
      \frac{\hbar^2l(l+1)}{2mr^2}.
    \]
  </div>
  <div class="teacher"><b>教师讲法：</b>只强调“三维 = 径向 × 角向”。角向部分不是难度，而是把 \(L^2,L_z\) 的本征函数拿过来；真正的新内容是径向方程和有效势。</div>
  <div class="student"><b>学生任务：</b>记住 \(l,m\) 的取值范围，看到球谐函数能反应出“这是角动量本征态”。</div>

  <h3>4.2 氢原子：一个 Coulomb 势的精确解</h3>
  <div class="keybox">
    \[
      V(r)=-\frac{1}{4\pi\epsilon_0}\frac{e^2}{r},
      \qquad
      \boxed{E_n=-\frac{13.6\,\mathrm{eV}}{n^2}}.
    \]
    <p>量子数：\(n=1,2,\dots\)，\(l=0,\dots,n-1\)，\(m=-l,\dots,l\)；径向节点数 \(n-l-1\)；不计自旋简并度 \(n^2\)，计自旋 \(2n^2\)。</p>
    <p>玻尔半径 \(a_0=0.529\times10^{-10}\,\mathrm m\)；基态 \(E_1=-13.6\,\mathrm{eV}\)。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>先让学生记“能级只由 \(n\) 决定、\(l\) 的简并来自 Coulomb 势的特殊性”，再强调“径向节点 \(n-l-1\)”；不要把 \(n,l,m\) 三个量子数的来源讲乱。</div>
  <div class="pitfall"><b>易错：</b>\(n=1\) 只能有 \(l=0,m=0\)；\(n=2\) 有 \(2s,2p\) 共 4 个轨道态（加自旋 8）；不要把 \(n\) 当作“电子个数”。</div>

  <h3>4.3 角动量代数：升降算符</h3>
  <div class="keybox">
    \[
      [L_i,L_j]=i\hbar\epsilon_{ijk}L_k,
      \qquad
      [L^2,L_z]=0,
    \]
    \[
      L_\pm=L_x\pm iL_y,
      \qquad
      L_\pm|l,m\rangle
      =\hbar\sqrt{(l\mp m)(l\pm m+1)}\,|l,m\pm1\rangle.
    \]
    <p>共同本征态：\(L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle\)，\(L_z|l,m\rangle=\hbar m|l,m\rangle\)；\(m=-l,\dots,l\)。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>“升降算符”不是新假设，而是从对易关系推出来的；它每次把 \(m\) 变 1，系数保证不破坏归一化。不要让学生死记系数，会推边界 \(m=\pm l\) 即可。</div>

  <h3>4.4 自旋 1/2 与磁场</h3>
  <div class="keybox">
    \[
      S^2|s,m_s\rangle=\hbar^2s(s+1)|s,m_s\rangle,
      \quad
      s=\frac12,\quad
      S_z|\chi_\pm\rangle=\pm\frac\hbar2|\chi_\pm\rangle.
    \]
    <p>泡利矩阵：</p>
    \[
      S_x=\frac\hbar2\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
      S_y=\frac\hbar2\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
      S_z=\frac\hbar2\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
    \]
    <p>磁场中 \(H=-\gamma\mathbf B\cdot\mathbf S\)；SG 实验中束流分成 \(2s+1=2\) 束；沿 \(z\) 的恒定场使自旋绕 \(z\) 以 \(\omega=\gamma B\) 进动。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>自旋不是“小球在转”，而是角动量的内禀版本；用 SG 实验和 Pauli 矩阵让学生接受这个实验事实。不要把自旋写成普通转动。</div>
  <div class="pitfall"><b>易错：</b>电子 \(\gamma\lt0\)，进动方向与经典带电球不同；测 \(S_z\) 得 \(\pm\hbar/2\)，不是任意值；\(S_x\) 与 \(S_z\) 不对易。</div>

  <h3>4.4.5 角动量合成</h3>
  <div class="keybox">
    \[
      \frac12\otimes\frac12=1\oplus0.
    \]
    <p>三重态 \(s=1\)：\(|\uparrow\uparrow\rangle\)、\(\frac1{\sqrt2}(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle)\)、\(|\downarrow\downarrow\rangle\)；单态 \(s=0\)：\(\frac1{\sqrt2}(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)\)。</p>
  </div>
  <div class="pitfall"><b>易错：</b>两个自旋 \(1/2\) 的“总自旋”不是只能取 \(1\)，还有 \(s=0\)；三重态和单态的空间/自旋对称性相反。</div>
</section>

<section class="guide-sec" id="ch5">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>第5章：全同粒子</h2><p>关键词：交换、Pauli、交换力、氦原子、费米气体。</p></div></div>

  <h3>5.1 两体问题与交换对称性</h3>
  <div class="keybox">
    <p>两体哈密顿量换到质心 \(R\) 和相对 \(r\)，质量换为约化质量 \(\mu\)：</p>
    \[
      \mu=\frac{m_1m_2}{m_1+m_2}.
    \]
    <p>全同粒子交换：</p>
    \[
      P\psi(1,2)=\psi(2,1)=\pm\psi(1,2);
    \]
    <p>玻色子取 +，费米子取 −；全同费米子不能占据同一完全单粒子态（Pauli 原理）。</p>
    <p>交换力：</p>
    \[
      \langle(x_1-x_2)^2\rangle_\pm
      =\langle(x_1-x_2)^2\rangle_d
      \mp2|\langle a|b\rangle|^2.
    \]
    <p>玻色子倾向靠近，费米子倾向远离。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>交换对称性不是“力”，而是波函数的对称要求；交换力是这种对称性在空间概率分布上的表现。用 \(|\psi_\pm|^2\) 直接看出来。</div>

  <h3>5.2 原子：氦原子与壳层</h3>
  <div class="keybox">
    <p>忽略电子–电子排斥的独立粒子模型：</p>
    \[
      E\approx2\times(-54.4\,\mathrm{eV})=-108.8\,\mathrm{eV},
      \]
    <p>实验值约 \(-78.975\,\mathrm{eV}\)；排斥使能量升高约 \(30\,\mathrm{eV}\)。</p>
    <p>氦基态空间波函数对称，所以自旋必须是单态；氦的交换能来自空间/自旋对称性。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>不要把独立粒子模型当精确解；它只解释“为什么能级大约是这个量级”。周期表用“泡利原理 + 能级顺序 + 自旋”讲，不要讲成“电子按经典轨道排队”。</div>

  <h3>5.3 固体：自由电子气与费米面</h3>
  <div class="keybox">
    <p>自由电子气：每个 \(k\) 态两个自旋，</p>
    \[
      k_F=(3\pi^2n)^{1/3},
      \qquad
      E_F=\frac{\hbar^2k_F^2}{2m}.
    \]
    \[
      E_{\rm tot}=\frac35NE_F,
      \qquad
      P=\frac23\frac{E_{\rm tot}}{V}.
    \]
    <p>零温下电子仍从最低能级填到费米能；费米面是 \(k\) 空间的球面。周期势会打开能隙，形成能带（定性）。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>只讲 Sommerfeld 自由电子气，不展开 Bloch 定理证明；重点是“Pauli 原理 + 费米统计”导致的零温压力和费米面。</div>

  <h3>5.4 量子统计：费米/玻色分布</h3>
  <div class="keybox">
    \[
      f_{\rm FD}(\epsilon)=\frac1{e^{(\epsilon-\mu)/kT}+1},
      \qquad
      f_{\rm BE}(\epsilon)=\frac1{e^{(\epsilon-\mu)/kT}-1}.
    \]
    <p>经典极限 \(e^{(\epsilon-\mu)/kT}\gg1\) 时，两者都退化为 Maxwell–Boltzmann；低温/高密度时量子统计不可忽略。</p>
    <p>光子 \(\mu=0\)，满足 Planck 分布；玻色子可发生 BEC，费米子遵循 Pauli 原理。</p>
  </div>
  <div class="pitfall"><b>易错：</b>费米分布不是“经典概率”的修正版；BEC 不是“玻色子互相吸引”；光子数不守恒所以 \(\mu=0\)。</div>
</section>

<section class="guide-sec" id="thread">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>主线串讲：从角动量到交换</h2><p>一条线把两章串起来。</p></div></div>
  <div class="keybox">
    <p><b>第4章：</b>球对称势 → 角向本征函数 \(Y_{lm}\) → 角动量量子化 → 自旋是内禀角动量 → 角动量合成给三重态/单态。</p>
    <p><b>第5章：</b>全同粒子 → 交换对称性 → 玻色/费米 → 费米子填到费米面 → 原子壳层、金属费米气、零温简并压。</p>
  </div>
  <div class="teacher"><b>教师讲法：</b>最后用一句话收束：“自旋是第4章的角动量，Pauli 是第5章的交换对称性；两者合起来决定原子壳层和费米面。”</div>
</section>

<section class="guide-sec" id="formulas">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>关键结论速查</h2><p>考前最后一遍。</p></div></div>
  <div class="table-wrap">
  <table class="handout-table">
    <thead><tr><th>主题</th><th>结论</th><th>要点</th></tr></thead>
    <tbody>
      <tr><td>氢原子能级</td><td>\(E_n=-13.6\,\mathrm{eV}/n^2\)；简并 \(n^2\)（加自旋 \(2n^2\)）</td><td>\(l=0,\dots,n-1\)，\(m=-l,\dots,l\)；径向节点 \(n-l-1\)</td></tr>
      <tr><td>角动量</td><td>\(L^2=\hbar^2l(l+1)\)，\(L_z=\hbar m\)</td><td>\(L_\pm\) 升降；\(m=-l,\dots,l\)</td></tr>
      <tr><td>自旋 1/2</td><td>\(S_z=\pm\hbar/2\)；\(S_x,S_y,S_z\) 满足角动量代数</td><td>Pauli 矩阵；SG 两束；Larmor 进动</td></tr>
      <tr><td>角动量合成</td><td>\(1/2\otimes1/2=1\oplus0\)</td><td>三重态/单态；空间–自旋对称性</td></tr>
      <tr><td>全同粒子</td><td>玻色：对称；费米：反对称</td><td>Pauli 原理；交换力</td></tr>
      <tr><td>氦原子</td><td>独立粒子 \(-108.8\,\mathrm{eV}\)；实验 \(-78.975\,\mathrm{eV}\)</td><td>电子排斥使能量升高；基态自旋单态</td></tr>
      <tr><td>自由电子气</td><td>\(k_F=(3\pi^2n)^{1/3}\)，\(E_F=\hbar^2k_F^2/2m\)，\(P=2E_{\rm tot}/3V\)</td><td>自旋因子 2；八分之一球；零温简并压</td></tr>
      <tr><td>量子统计</td><td>FD: \(+1\) 分母；BE: \(-1\) 分母</td><td>经典极限 \(e^{(\epsilon-\mu)/kT}\gg1\)；光子 \(\mu=0\)</td></tr>
    </tbody>
  </table>
  </div>
</section>

<section class="guide-sec" id="templates">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>做题模板：五类题</h2></div></div>
  <div class="template"><h3>模板 A：氢原子量子数</h3><ol>
    <li>给 \(n\)：先写 \(l=0,\dots,n-1\)，\(m=-l,\dots,l\)；</li>
    <li>简并：\(\sum_{l=0}^{n-1}(2l+1)=n^2\)；加自旋 \(2n^2\)；</li>
    <li>径向节点：\(n-l-1\)；总节点：\(n-1\)（含径向+角向）。</li>
  </ol></div>
  <div class="template"><h3>模板 B：角动量测量</h3><ol>
    <li>确认 \(l\)，列出 \(m=-l,\dots,l\) 基底；</li>
    <li>把给定态展开；</li>
    <li>测 \(L_z\) 概率 = \(|c_m|^2\)；测 \(L_x,L_y\) 先找对应本征基；</li>
    <li>用 \(L_\pm\) 算矩阵元。</li>
  </ol></div>
  <div class="template"><h3>模板 C：自旋测量与 Pauli</h3><ol>
    <li>归一化 \(\chi\)；</li>
    <li>\(S_z\) 概率直接看 \(|a|^2,|b|^2\)；</li>
    <li>\(S_x\) 概率用 \((a\pm b)/\sqrt2\)；</li>
    <li>两个自旋合成：先判断 \(s=1\) 三重态/ \(s=0\) 单态，再检查空间对称性。</li>
  </ol></div>
  <div class="template"><h3>模板 D：全同粒子与交换</h3><ol>
    <li>先写单粒子态；</li>
    <li>按玻色/费米做对称/反对称化；</li>
    <li>检查 Pauli：费米子不能同态；</li>
    <li>交换力/能级移动用对称性判断。</li>
  </ol></div>
  <div class="template"><h3>模板 E：自由电子气</h3><ol>
    <li>由 \(n\) 和自旋 2 求 \(k_F=(3\pi^2n)^{1/3}\)；</li>
    <li>\(E_F=\hbar^2k_F^2/2m\)；</li>
    <li>\(E_{\rm tot}=3NE_F/5\)，\(P=2E_{\rm tot}/3V\)；</li>
    <li>检查自旋因子和八分之一球。</li>
  </ol></div>
</section>

<section class="guide-sec" id="practice">
  <div class="sec-head"><div class="sec-num">06</div><div><h2>PPT / 作业配套练习</h2><p>五道题，均有来源与解答。</p></div></div>

  <article class="qcard"><div class="qhead"><div class="qnum">练1</div><h2>氢原子 \(n=3\) 的量子数与简并</h2><span class="tag">课件 5-2 p09</span></div><div class="qbody">
    <div class="problem"><span class="problem-label">题目</span><p>写出氢原子 \(n=3\) 的所有 \((l,m)\)，求轨道简并度（不计/计自旋）和径向节点数。</p></div>
    <div class="result"><span class="result-label">解</span>
      <p>\(l=0\): \(m=0\)；\(l=1\): \(m=-1,0,1\)；\(l=2\): \(m=-2,-1,0,1,2\)。共 \(1+3+5=9=n^2\) 个；计自旋 \(18\) 个。径向节点 \(n-l-1\)：\(2,1,0\)。</p>
    </div>
  </div></article>

  <article class="qcard"><div class="qhead"><div class="qnum">练2</div><h2>角动量 \(l=1\) 的 \(L_x\) 测量</h2><span class="tag">课件 5-3 衍生</span></div><div class="qbody">
    <div class="problem"><span class="problem-label">题目</span><p>\(l=1\)，粒子处于 \(|1,0\rangle\)（\(L_z\) 本征态）。测量 \(L_x\)，求得到 \(\hbar,-\hbar,0\) 的概率。</p></div>
    <div class="result"><span class="result-label">解</span><p>在 \(m_z\) 基下，\(L_x=\frac\hbar{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}\)。本征值 \(\pm\hbar,0\)；对 \(|0\rangle=(0,1,0)^T\)，概率 \(P(\pm\hbar)=1/2\)，\(P(0)=0\)。</p></div>
  </div></article>

  <article class="qcard"><div class="qhead"><div class="qnum">练3</div><h2>自旋态测量</h2><span class="tag">作业：自旋小测</span></div><div class="qbody">
    <div class="problem"><span class="problem-label">题目</span><p>\(\chi=(1,\sqrt3)^T/2\)，求测 \(S_z\)、\(S_x\) 得 \(\pm\hbar/2\) 的概率及 \(\langle S_x\rangle\)。</p></div>
    <div class="result"><span class="result-label">解</span><p>\(P(S_z=+)=1/4\)，\(P(S_z=-)=3/4\)；\(P(S_x=+)=(2+\sqrt3)/4\)，\(P(S_x=-)=(2-\sqrt3)/4\)；\(\langle S_x\rangle=\hbar\sqrt3/4\)。</p></div>
  </div></article>

  <article class="qcard"><div class="qhead"><div class="qnum">练4</div><h2>两个全同费米子在一维无限深势阱</h2><span class="tag">课件 6-1</span></div><div class="qbody">
    <div class="problem"><span class="problem-label">题目</span><p>两个全同费米子处于无限深势阱。若自旋相同，最低总能量是多少？若自旋相反（单态）呢？</p></div>
    <div class="result"><span class="result-label">解</span><p>自旋相同 → 空间必须反对称 → 占据 \(n=1,2\)，总能量 \(E_1+E_2=5E_1\)。自旋相反、空间对称 → 可同占 \(n=1\)，总能量 \(2E_1\)。</p></div>
  </div></article>

  <article class="qcard"><div class="qhead"><div class="qnum">练5</div><h2>银的自由电子气</h2><span class="tag">课件 6-3</span></div><div class="qbody">
    <div class="problem"><span class="problem-label">题目</span><p>银的电子密度 \(n=5.9\times10^{28}\,\mathrm{m^{-3}}\)，求 \(k_F,E_F\)（0 K）。</p></div>
    <div class="result"><span class="result-label">解</span><p>\(k_F=(3\pi^2n)^{1/3}\approx1.20\times10^{10}\,\mathrm{m^{-1}}\)，\(E_F=\hbar^2k_F^2/(2m)\approx8.85\times10^{-19}\,\mathrm J\approx5.53\,\mathrm{eV}\)。</p></div>
  </div></article>
</section>

<section class="guide-sec" id="mistakes">
  <div class="sec-head"><div class="sec-num">07</div><div><h2>学生最常错的 10 个点</h2></div></div>
  <div class="pitfall"><ol>
    <li>氢原子 \(n\) 与 \(l\) 的范围写错；</li>
    <li>忘记 \(l\lt n\)；</li>
    <li>把径向节点数写成 \(n\)；</li>
    <li>把自旋当经典转动；</li>
    <li>把三重态/单态的自旋对称性写反；</li>
    <li>认为全同费米子可以同态；</li>
    <li>忘记交换力来自波函数对称性；</li>
    <li>费米气体漏掉自旋 2 或八分之一球；</li>
    <li>把 FD/BE 分母的 \(\pm1\) 写反；</li>
    <li>把光子气体当成粒子数守恒。</li>
  </ol></div>
</section>

<section class="guide-sec" id="tests">
  <div class="sec-head"><div class="sec-num">08</div><div><h2>10 道自测</h2></div></div>
  <details class="q-card"><summary>Q1　氢原子 \(n=2\) 的简并度（计自旋）？</summary><div class="q-answer"><p>轨道 \(n^2=4\)，计自旋 \(2n^2=8\)。</p></div></details>
  <details class="q-card"><summary>Q2　\(n=3,l=1\) 的径向节点数？</summary><div class="q-answer"><p>\(n-l-1=1\)。</p></div></details>
  <details class="q-card"><summary>Q3　\(L^2\) 与 \(L_z\) 是否对易？为什么可以共同本征？</summary><div class="q-answer"><p>对易；\(L^2\) 是转动标量，故 \([L^2,L_z]=0\)。</p></div></details>
  <details class="q-card"><summary>Q4　两个自旋 \(1/2\) 的态空间维数？</summary><div class="q-answer"><p>\(2\times2=4\)，分成 \(s=1\)（3 个）和 \(s=0\)（1 个）。</p></div></details>
  <details class="q-card"><summary>Q5　全同费米子的总波函数交换后如何？</summary><div class="q-answer"><p>反对称，乘 \(-1\)。</p></div></details>
  <details class="q-card"><summary>Q6　氦基态为什么是自旋单态？</summary><div class="q-answer"><p>空间基态对称，费米子总波函数要反对称，所以自旋必须反对称（单态）。</p></div></details>
  <details class="q-card"><summary>Q7　自由电子气 \(k_F\) 中自旋因子在哪里？</summary><div class="q-answer"><p>已包含在 \(k_F=(3\pi^2n)^{1/3}\) 的公式里；每个 \(k\) 态 2 个自旋。</p></div></details>
  <details class="q-card"><summary>Q8　零温自由电子气为什么有压力？</summary><div class="q-answer"><p>Pauli 原理使电子不能全占最低能级，费米球有有限体积，能量随体积变化。</p></div></details>
  <details class="q-card"><summary>Q9　FD 与 BE 分布差在哪里？</summary><div class="q-answer"><p>分母分别 \(+1\) 与 \(-1\)；经典极限都回到 Maxwell–Boltzmann。</p></div></details>
  <details class="q-card"><summary>Q10　光子为什么 \(\mu=0\)？</summary><div class="q-answer"><p>光子数不守恒，系统可吸收/发射光子。</p></div></details>
</section>

<section class="guide-sec" id="board">
  <div class="sec-head"><div class="sec-num">09</div><div><h2>板书 / PPT 建议</h2></div></div>
  <div class="board">
    <p><b>第一节课：</b>左边写“三维分离：\(R(r)Y_{lm}\)”；中间写“氢原子：\(n,l,m\)”；右边写“角动量→自旋→合成”。</p>
    <p><b>第二节课：</b>左边写“交换：\(P\psi=\pm\psi\)”；中间写“Pauli → 氦/原子壳层”；右边写“费米气体→费米面”。</p>
    <p><b>PPT：</b>每节课 8–10 页，图优先；不要放长推导，推导放详细附册。</p>
  </div>
</section>
</main>
<footer class="foot">
  <span>量子力学 第4–5章 · 90 分钟复习讲义</span>
  <span><a href="qm_ch4_5_derivations.html">详细推导附册</a> · <a href="outline_qm.html">返回提纲</a></span>
</footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 第4–5章 · 90 分钟复习讲义</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学第4–5章90分钟复习讲义：三维空间、氢原子、角动量、自旋、全同粒子、原子、固体与量子统计。">',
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
  .lesson-table, .handout-table { width:100%; border-collapse:collapse; font-size:.82rem; }
  .lesson-table th, .lesson-table td, .handout-table th, .handout-table td { border-bottom:1px solid #e3eee9; padding:7px 8px; vertical-align:top; }
  .lesson-table th, .handout-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .board { margin:10px 0; padding:12px 15px; border-radius:10px; background:#243447; color:#f3f7fb; line-height:1.7; }
  .board p { margin:6px 0; }
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
