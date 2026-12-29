# -*- coding: utf-8 -*-
"""Build the 2024A / 2025 QM final exam analysis and solutions."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_exams_2024A_2025_solutions.html"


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
    <div class="crumb"><a href="index.html">物理 · 提纲阅读器</a><span>/</span><a href="outline_qm.html">量子力学</a><span>/</span><span>2024A / 2025 真题解析</span></div>
    <p class="kicker">Quantum Mechanics · Past Papers</p>
    <h1>量子力学 2024A / 2025 真题<br>考点分析与参考答案</h1>
    <p class="sub">两份试卷均为暨南大学量子力学 A 卷。本文按“判断—选择—填空—简答/证明—计算”逐题给出答案与思路；计算题保留完整推导。非官方答案，个别题目标注了约定。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="#analysis">考点分析</a>
      <a class="btn btn-ghost" href="#y2025">2025 答案</a>
      <a class="btn btn-ghost" href="#y2024">2024A 答案</a>
    </div>
    <div class="hero-meta"><span>2025 A 卷</span><span>2024A 卷</span><span>全卷参考解答</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="导航">
  <div class="quicknav-in">
    <span class="qn-label">导航</span>
    <a class="qlink" href="#analysis">考点分析</a>
    <a class="qlink" href="#y2025">2025 A 卷</a>
    <a class="qlink" href="#y2024">2024A 卷</a>
    <a class="qlink" href="#repeat">重复考点</a>
    <a class="qlink" href="#strategy">复习建议</a>
  </div>
</nav>

<main class="page">

<section class="exam-sec" id="analysis">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>考点分析：两张卷子考了什么</h2><p>先看结构，再逐题对答案。</p></div></div>

  <div class="table-wrap">
  <table class="exam-table">
    <thead><tr><th>题型</th><th>2025 A 卷</th><th>2024A 卷</th><th>主要考点</th></tr></thead>
    <tbody>
      <tr><td>判断</td><td>10×1=10</td><td>10×1=10</td><td>波函数、定态、Heisenberg、有限深阱、费米/玻色、谱线、自发辐射、散射</td></tr>
      <tr><td>选择</td><td>10×2=20</td><td>10×2=20</td><td>算符性质、谐振子、三维谐振子、类氢原子、对易子、自旋单态、精细结构、选择定则、测量、Ehrenfest</td></tr>
      <tr><td>填空</td><td>7×2=14</td><td>7×2=14</td><td>自旋归一化、内积、二能级矩阵、散射振幅/截面、寿命</td></tr>
      <tr><td>简答/证明</td><td>2 题=16</td><td>3 题=16</td><td>概率流、厄米算符、乘积厄米、选择定则、散射概念</td></tr>
      <tr><td>计算</td><td>3 题=40</td><td>3 题=40</td><td>一维无限深阱、自旋、三维方势阱简并微扰、期望值、对易子与维里定理、Feynman–Hellmann</td></tr>
    </tbody>
  </table>
  </div>

  <div class="keybox">
    <b>命题风格：</b>基础概念占 44 分（判断+选择+填空），其余 56 分集中在“波函数/测量/角动量/散射/微扰”五条线。两张卷子重复率很高：三维谐振子、类氢原子能级、Ehrenfest 定理、自旋测量、散射截面、氦原子/自发辐射、一维无限深阱都反复出现。
  </div>

  <div class="table-wrap">
  <table class="exam-table">
    <thead><tr><th>高频模块</th><th>2025</th><th>2024A</th><th>复习动作</th></tr></thead>
    <tbody>
      <tr><td>波函数与测量</td><td>判断 1–4，选择 1、10，简答 1</td><td>判断 1–5，选择 1–2、10，简答 1</td><td>归一化、Born、算符、Ehrenfest、概率流</td></tr>
      <tr><td>一维/三维势阱</td><td>计算 1、3</td><td>计算 1</td><td>无限深阱能级、展开、简并微扰</td></tr>
      <tr><td>谐振子</td><td>选择 2、3</td><td>选择 1–3，计算 3</td><td>升降算符、<span style="white-space:nowrap">\(E_n\)</span>、Feynman–Hellmann</td></tr>
      <tr><td>氢原子/角动量/自旋</td><td>选择 4–9，填空 1–3，计算 2</td><td>选择 4、5、7–9，填空 1–3</td><td>Rydberg 标度、自旋矩阵、角动量合成、好量子数</td></tr>
      <tr><td>散射</td><td>判断 10，填空 4</td><td>简答 3</td><td>\(d\sigma/d\Omega=|f|^2\)、分波、光学定理</td></tr>
      <tr><td>微扰/辐射</td><td>选择 7、8，计算 3</td><td>选择 6、9，简答 2</td><td>精细/超精细、选择定则、简并微扰</td></tr>
    </tbody>
  </table>
  </div>
</section>

<section class="exam-sec" id="y2025">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>2025 A 卷 · 参考答案</h2><p>2025—2026 学年第 1 学期，徐繁荣，2026-01-15。</p></div></div>

  <h3>一、判断题</h3>
  <div class="table-wrap"><table class="exam-table answer-table">
    <thead><tr><th>题</th><th>答案</th><th>理由</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>×</td><td>波函数本身是概率幅；\(|\Psi|^2\) 才是概率密度。</td></tr>
      <tr><td>2</td><td>✓</td><td>Heisenberg 不确定关系：\(\sigma_x\sigma_p\ge\hbar/2\)。</td></tr>
      <tr><td>3</td><td>×</td><td>无限深阱本征函数宇称交替；\(n\) 奇为偶、\(n\) 偶为奇（以中心为原点）。</td></tr>
      <tr><td>4</td><td>×</td><td>定态方程 \(H\psi=E\psi\) 描述定态；含时演化由 TDSE 描述。</td></tr>
      <tr><td>5</td><td>✓</td><td>有限深阱有 \(E\lt0\) 束缚态，也有 \(E\gt0\) 散射态。</td></tr>
      <tr><td>6</td><td>×</td><td>Bohr 轨道电子速度 \(v=\alpha c\approx2.2\times10^6\,\mathrm{m/s}\lt c\)；电子是点粒子，没有“经典赤道”。只有把电子硬当成有经典半径的刚体并令自旋为 \(\hbar/2\)，才会得到表面超光速——那正说明经典刚体模型失效。</td></tr>
      <tr><td>7</td><td>✓*</td><td>全同费米子总波函数交换反对称。严格说，若只交换空间坐标而不交换自旋，空间部分不一定反号；本题按“总波函数”理解。</td></tr>
      <tr><td>8</td><td>✓</td><td>Balmer 系是 \(n\ge3\to n=2\)，其中包含可见光波段。</td></tr>
      <tr><td>9</td><td>✓</td><td>无外场激发、自动跃迁并发射光子，是自发辐射。</td></tr>
      <tr><td>10</td><td>×</td><td>Thomson 散射总截面有限（\(\sigma_T\)）；总截面发散的是 Coulomb/Rutherford 散射，不能混为一谈。</td></tr>
    </tbody>
  </table></div>

  <h3>二、选择题</h3>
  <div class="table-wrap"><table class="exam-table answer-table">
    <thead><tr><th>题</th><th>答案</th><th>要点</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>D</td><td>厄米算符本征值必为实数；D 错。</td></tr>
      <tr><td>2</td><td>B</td><td>\(\Psi=A(4\psi_0+3\psi_1)\)，归一化 \(|A|^2(16+9)=1\)，故 \(A=1/5\)。</td></tr>
      <tr><td>3</td><td>C</td><td>三维各向同性谐振子 \(E_n=(n+\frac32)\hbar\omega\)，\(n=n_x+n_y+n_z\)。</td></tr>
      <tr><td>4</td><td>C</td><td>类氢原子 Coulomb 耦合乘以 \(Z\)，能级/Rydberg 常数按 \(Z^2\) 标度：\(R(Z)=Z^2R\)。</td></tr>
      <tr><td>5</td><td>D</td><td>\([L_x,L_z]=-i\hbar L_y\)，D 的符号写反；其余三项正确。</td></tr>
      <tr><td>6</td><td>B</td><td>两个自旋 \(1/2\) 的单态是 \(\frac{1}{\sqrt2}(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)\)。</td></tr>
      <tr><td>7</td><td>C</td><td>Bohr 能级是精确解；精细结构、超精细、弱场 Zeeman 都要微扰。</td></tr>
      <tr><td>8</td><td>D</td><td>电偶极矩阵元要求 \(\Delta l=\pm1\)；\(\Delta l=0\) 不为允许项。</td></tr>
      <tr><td>9</td><td>A</td><td>态中 \(\chi_+\) 系数模平方 \(1/3\)，\(\chi_-\) 系数模平方 \(2/3\)；故 \(S_z=\hbar/2\) 概率 \(1/3\)，\(-\hbar/2\) 概率 \(2/3\)。</td></tr>
      <tr><td>10</td><td>D</td><td>TDSE 应为 \(i\hbar\partial_t\Psi=H\Psi\)，D 写成 \(-i\hbar\partial_t\Psi=H\Psi\)。</td></tr>
    </tbody>
  </table></div>

  <h3>三、填空题</h3>
  <ol class="answer-list">
    <li>\(\chi=A\binom{3i}{4}\)，归一化 \(|A|^2(9+16)=1\)，取 \(A=1/5\)；\(\displaystyle \langle S_z\rangle=\frac\hbar2\left(\frac{9}{25}-\frac{16}{25}\right)=-\frac{7}{50}\hbar\)。</li>
    <li>\(\alpha=(1,-2i,-1)\)，\(\beta=(i,0,2)\)，\(\alpha^*=(1,2i,-1)\)：\(\langle\alpha|\beta\rangle=1\cdot i+0+(-1)\cdot2=i-2\)。</li>
    <li>矩阵 \(\epsilon\begin{pmatrix}1&1\\1&-1\end{pmatrix}\)，本征值 \(\pm\sqrt2\,\epsilon\)。</li>
    <li>\(\displaystyle \frac{d\sigma}{d\Omega}=|f(\Omega)|^2\)；\(\displaystyle \sigma_{\rm tot}=\frac{4\pi}{k^2}\sum_{l=0}^\infty(2l+1)\sin^2\delta_l=\frac{4\pi}{k}\operatorname{Im}f(0)\)。</li>
    <li>\(\displaystyle t_{1/2}=\tau\ln2\)（\(\tau\) 为寿命）。</li>
  </ol>

  <h3>四、简答与证明</h3>
  <article class="answer-card">
    <h4>1（6 分）概率与概率流</h4>
    <p><b>(1)</b> \(P_{ab}=\int_a^b|\Psi(x,t)|^2dx\)。</p>
    <p><b>(2)</b> TDSE 及其共轭：</p>
    \[
      i\hbar\partial_t\Psi=-\frac{\hbar^2}{2m}\partial_x^2\Psi+V\Psi,
      \quad
      -i\hbar\partial_t\Psi^*=-\frac{\hbar^2}{2m}\partial_x^2\Psi^*+V\Psi^*.
    \]
    <p>用 \(\partial_t(\Psi^*\Psi)=\Psi^*\partial_t\Psi+\Psi\partial_t\Psi^*\)，乘以相应方程并相减：</p>
    \[
      \partial_t|\Psi|^2
      =-\frac{i\hbar}{2m}\partial_x
      \left(\Psi^*\partial_x\Psi-\Psi\partial_x\Psi^*\right)
      =-\partial_xJ,
    \]
    <p>其中 \(J=\dfrac{i\hbar}{2m}(\Psi\partial_x\Psi^*-\Psi^*\partial_x\Psi)\)。对 \([a,b]\) 积分：</p>
    \[
      \frac{dP_{ab}}{dt}
      =-\int_a^b\partial_xJ\,dx
      =J(a,t)-J(b,t).
    \]
  </article>

  <article class="answer-card">
    <h4>2（10 分）\(Q=i\,d/d\phi\) 的厄米性与本征态</h4>
    <p><b>(1) 厄米？</b>是。对周期函数 \(f,g\)，分部积分：</p>
    \[
      \langle f|Qg\rangle
      =\int_0^{2\pi}f^*\,i g'\,d\phi
      =i[f^*g]_0^{2\pi}-i\int_0^{2\pi}f'^*g\,d\phi
      =-i\int f'^*g\,d\phi,
    \]
    \[
      \langle Qf|g\rangle
      =\int (if')^*g\,d\phi
      =-i\int f'^*g\,d\phi.
    \]
    <p>两者相等；边界项因周期边界为零，所以 \(Q\) 厄米。</p>
    <p><b>(2)</b> 令 \(Q\psi=\lambda\psi\)，则 \(i\psi'=\lambda\psi\)，解为</p>
    \[
      \psi_\lambda(\phi)=e^{-i\lambda\phi}.
    \]
    <p>周期性 \(\psi(\phi+2\pi)=\psi(\phi)\) 要求 \(\lambda\in\mathbb Z\)。也可写成 \(\psi_m=e^{im\phi}\)，此时本征值为 \(-m\)；总之本征值是全体整数。</p>
    <p><b>(3)</b> 每个整数本征值只对应一个独立周期本征函数，因此本征态<b>非简并</b>。</p>
  </article>

  <h3>五、计算题</h3>
  <article class="answer-card">
    <h4>1（10 分）一维无限深阱：\(\Psi(x,0)=Ax(a-x)\)</h4>
    <p><b>(1) 归一化：</b></p>
    \[
      1=A^2\int_0^ax^2(a-x)^2dx
      =A^2\frac{a^5}{30}
      \quad\Longrightarrow\quad
      A=\sqrt{\frac{30}{a^5}}.
    \]
    <p><b>(2) 展开系数：</b>\(\psi_n=\sqrt{2/a}\sin(n\pi x/a)\)，</p>
    \[
      c_n=\sqrt{\frac2a}\int_0^a
      \sqrt{\frac{30}{a^5}}x(a-x)\sin\frac{n\pi x}{a}dx.
    \]
    <p>令 \(y=n\pi x/a\)，用 \(\int_0^\pi y(\pi-y)\sin(ny)\,dy=4/n^3\)（\(n\) 奇；偶 \(n\) 为 0），得</p>
    \[
      c_n=\begin{cases}
      \dfrac{8\sqrt{15}}{\pi^3n^3},&n\text{ 奇},\\
      0,&n\text{ 偶}.
      \end{cases}
    \]
    <p><b>(3) 任意时刻：</b></p>
    \[
      \Psi(x,t)=\sum_{n\text{ 奇}}
      \frac{8\sqrt{15}}{\pi^3n^3}
      \sqrt{\frac2a}\sin\frac{n\pi x}{a}
      e^{-iE_nt/\hbar},
      \quad
      E_n=\frac{n^2\pi^2\hbar^2}{2ma^2}.
    \]
  </article>

  <article class="answer-card">
    <h4>2（10 分）自旋</h4>
    <p><b>(1)</b> \(S_z=\frac\hbar2\begin{pmatrix}1&0\\0&-1\end{pmatrix}\)，本征值 \(\pm\hbar/2\)，本征函数 \(\chi_+=\binom10,\chi_-=\binom01\)。</p>
    <p><b>(2)</b> \(\chi=\frac1{\sqrt6}\binom{1+i}{2}\)：</p>
    \[
      P(S_z=+\hbar/2)=\frac{|1+i|^2}{6}=\frac{2}{6}=\frac13,\qquad
      P(S_z=-\hbar/2)=\frac{4}{6}=\frac23.
    \]
  </article>

  <article class="answer-card">
    <h4>3（20 分）三维无限深阱与简并微扰</h4>
    <p><b>(1) 一般解：</b></p>
    \[
      \psi_{n_xn_yn_z}=\sqrt{\frac8{a^3}}
      \sin\frac{n_x\pi x}{a}\sin\frac{n_y\pi y}{a}\sin\frac{n_z\pi z}{a},
    \]
    \[
      E_{n_xn_yn_z}=\frac{\pi^2\hbar^2}{2ma^2}(n_x^2+n_y^2+n_z^2).
    \]
    <p>记 \(E_0=\pi^2\hbar^2/(2ma^2)\)。</p>
    <p><b>(2) 基态：</b>\((n_x,n_y,n_z)=(1,1,1)\)：</p>
    \[
      \psi_{111}=\sqrt{\frac8{a^3}}\sin\frac{\pi x}{a}\sin\frac{\pi y}{a}\sin\frac{\pi z}{a},
      \qquad E_{111}=3E_0.
    \]
    <p><b>(3) 第一激发态：</b>\((2,1,1),(1,2,1),(1,1,2)\)，能量 \(6E_0\)，三重简并。</p>
    <p><b>(4) 基态一级修正：</b>微扰只依赖 \(x,y\)，基态在 \(x,y\in[0,a/2]\) 的概率为 \(\frac12\cdot\frac12=\frac14\)：</p>
    \[
      E_{111}^{(1)}=\langle111|H'|111\rangle=\frac{V_0}{4}.
    \]
    <p><b>(5) 第一激发态的简并微扰：</b>令 \(A=|211\rangle,B=|121\rangle,C=|112\rangle\)。记</p>
    \[
      d=\langle A|H'|A\rangle=\langle B|H'|B\rangle=\langle C|H'|C\rangle=\frac{V_0}{4}.
    \]
    <p>\(A,C\) 与 \(B,C\) 的 \(z\) 部分重叠为 \(\int_0^a\sin\frac{\pi z}{a}\sin\frac{2\pi z}{a}dz=0\)，故 \(H'_{AC}=H'_{BC}=0\)。而</p>
    \[
      H'_{AB}
      =V_0\left(\int_0^{a/2}\frac2a\sin\frac{2\pi x}{a}\sin\frac{\pi x}{a}dx\right)
      \left(\int_0^{a/2}\frac2a\sin^2\frac{\pi y}{a}dy\right)
      =\frac{2V_0}{3\pi}.
    \]
    <p>因此在这三个态张成的子空间：</p>
    \[
      H'=\begin{pmatrix}
      d&c&0\\ c&d&0\\ 0&0&d
      \end{pmatrix},
      \qquad c=\frac{2V_0}{3\pi}.
    \]
    <p>本征值：</p>
    \[
      E^{(1)}_+=\frac{V_0}{4}+\frac{2V_0}{3\pi},\qquad
      E^{(1)}_-=\frac{V_0}{4}-\frac{2V_0}{3\pi},\qquad
      E^{(1)}_C=\frac{V_0}{4}.
    \]
    <p>好量子态：</p>
    \[
      |+\rangle=\frac{|211\rangle+|121\rangle}{\sqrt2},\quad
      |-\rangle=\frac{|211\rangle-|121\rangle}{\sqrt2},\quad
      |112\rangle.
    \]
    <p>加上未微扰能级：\(E_\pm=6E_0+E^{(1)}_\pm\)，\(E_C=6E_0+V_0/4\)。</p>
  </article>
</section>

<section class="exam-sec" id="y2024">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>2024A 卷 · 参考答案</h2><p>2024—2025 学年第 1 学期，徐繁荣，2025-01-09。</p></div></div>

  <h3>一、判断题</h3>
  <div class="table-wrap"><table class="exam-table answer-table">
    <thead><tr><th>题</th><th>答案</th><th>理由</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>×</td><td>散射态/平面波在无穷远不趋于零；只有束缚态通常如此。波函数可以是非平方可积的平面波。</td></tr>
      <tr><td>2</td><td>✓</td><td>Heisenberg 不确定关系。</td></tr>
      <tr><td>3</td><td>×</td><td>自由粒子是连续谱、非束缚态；波包也不是定态。</td></tr>
      <tr><td>4</td><td>×</td><td>无限深阱基态是驻波，不是动量本征态（\(\langle p\rangle=0\)，但 \(\sigma_p\ne0\)）。</td></tr>
      <tr><td>5</td><td>✓</td><td>在周期边界下 \(d^2/d\phi^2\) 是厄米算符（分部积分两次，边界项为零）。</td></tr>
      <tr><td>6</td><td>✓</td><td>把引力当 Coulomb 耦合，\(a_g=\hbar^2/(G M_\odot m_\oplus^2)\sim10^{-138}\,\mathrm m\)，远小于 Planck 长度，确实是荒谬结论。</td></tr>
      <tr><td>7</td><td>×</td><td>玻色子交换对称，交换两个空间坐标后波函数不变号；题中说“正负号改变”是错的。</td></tr>
      <tr><td>8</td><td>✓</td><td>与 \(H_0,H'\) 都对易的算符可以同时对角化；若能标定 \(H_0\) 的简并态，就是好量子态。</td></tr>
      <tr><td>9</td><td>×</td><td>无外场、自动跃迁是自发辐射；题中称“受激辐射”错误。</td></tr>
      <tr><td>10</td><td>✓</td><td>Rutherford/Coulomb 散射截面对小角发散，总截面无穷大，反映库仑势长程。</td></tr>
    </tbody>
  </table></div>

  <h3>二、选择题</h3>
  <div class="table-wrap"><table class="exam-table answer-table">
    <thead><tr><th>题</th><th>答案</th><th>要点</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>B</td><td>\(\Psi=A(3\psi_0+4\psi_1)\)，\(|A|^2(9+16)=1\)，\(A=1/5\)。</td></tr>
      <tr><td>2</td><td>C</td><td>\(\langle x\rangle=2|c_0c_1|x_{01}\cos\omega t=\frac{24}{25}\sqrt{\frac{\hbar}{2m\omega}}\cos\omega t\)。</td></tr>
      <tr><td>3</td><td>C</td><td>三维各向同性谐振子 \(E_n=(n+\frac32)\hbar\omega\)。</td></tr>
      <tr><td>4</td><td>C</td><td>类氢原子能级 \(E_n(Z)=Z^2E_n\)。</td></tr>
      <tr><td>5</td><td>D</td><td>\([L_x,L_y]=i\hbar L_z\)，D 的负号错；其余正确。</td></tr>
      <tr><td>6</td><td>A</td><td>可见光波段以自发辐射为主。</td></tr>
      <tr><td>7</td><td>C</td><td>\(H=\epsilon\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\)，本征值 \(0,2\epsilon\)；非零者为 \(2\epsilon\)。</td></tr>
      <tr><td>8</td><td>C</td><td>氢原子基态 \(\langle r^2\rangle=3a_0^2\)。</td></tr>
      <tr><td>9</td><td>C</td><td>超精细结构来自电子自旋与核自旋的耦合（自旋–自旋）。</td></tr>
      <tr><td>10</td><td>D</td><td>TDSE 应为 \(i\hbar\partial_t\Psi=H\Psi\)。</td></tr>
    </tbody>
  </table></div>

  <h3>三、填空题</h3>
  <ol class="answer-list">
    <li>\(\chi=A\binom{3i}{4}\)，\(A=1/5\)；\(\langle S_x\rangle=0\)，\(\displaystyle \langle S_y\rangle=-\frac{12}{25}\hbar\)。</li>
    <li>\(\alpha=(i,-2,-i)\)，\(\beta=(i,0,2)\)：\(\langle\alpha|\beta\rangle=1+2i\)，\(\langle\beta|\alpha\rangle=1-2i\)。</li>
    <li>\(\displaystyle A_\ell^m=\hbar\sqrt{(\ell\mp m)(\ell\pm m+1)}\)（\(L_\pm f_\ell^m=A_\ell^mf_\ell^{m\pm1}\)）。</li>
    <li>\(\displaystyle t_{1/2}=\tau\ln2\)。</li>
  </ol>

  <h3>四、简答题</h3>
  <article class="answer-card">
    <h4>1（6 分）厄米算符与乘积</h4>
    <p><b>(1)</b> 厄米算符满足 \(Q^\dagger=Q\)，即对任意态 \(f,g\)：</p>
    \[
      \langle f|Qg\rangle=\langle Qf|g\rangle.
    \]
    <p><b>(2)</b> 两个厄米算符 \(A,B\) 的乘积仍为厄米，当且仅当 \([A,B]=0\)。证明：</p>
    \[
      (AB)^\dagger=B^\dagger A^\dagger=BA,
    \]
    <p>故 \(AB\) 厄米 \(\Leftrightarrow AB=BA\)。</p>
  </article>

  <article class="answer-card">
    <h4>2（4 分）选择定则与矩阵元</h4>
    <p><b>(1)</b> 电偶极跃迁的选择定则：\(\Delta \ell=\pm1\)（宇称变化）；\(\Delta m=0,\pm1\)。</p>
    <p><b>(2)</b> \(\langle310|r|421\rangle\)：\(n=3,\ell=1,m=0\) 到 \(n=4,\ell=2,m=1\)，有</p>
    \[
      \Delta\ell=+1,\qquad \Delta m=+1,
    \]
    <p>两者都允许，所以这个矩阵元<b>一般不为零</b>。</p>
  </article>

  <article class="answer-card">
    <h4>3（6 分）量子散射概念</h4>
    <p><b>(1)</b> 若“亮度”指入射通量 \(j\)（单位面积、单位时间的入射粒子数），则</p>
    \[
      \frac{d\sigma}{d\Omega}
      =\frac{1}{j}\frac{d\dot N}{d\Omega},
    \]
    <p>即单位入射通量、单位立体角内的散射率。</p>
    <p><b>(2)</b> 散射振幅：</p>
    \[
      \frac{d\sigma}{d\Omega}=|f(\theta,\phi)|^2.
    \]
    <p><b>(3)</b> 分波振幅 \(a_l=(e^{2i\delta_l}-1)/(2ik)\)，总截面</p>
    \[
      \sigma_{\rm tot}
      =\frac{4\pi}{k^2}\sum_{l=0}^\infty(2l+1)\sin^2\delta_l
      =4\pi\sum_{l=0}^\infty(2l+1)|a_l|^2
      =\frac{4\pi}{k}\operatorname{Im}f(0).
    \]
  </article>

  <h3>五、计算题</h3>
  <article class="answer-card">
    <h4>1（14 分）一维无限深阱的期望值与不确定度</h4>
    <p>\(\psi_n=\sqrt{2/a}\sin(n\pi x/a)\)，\(E_n=n^2\pi^2\hbar^2/(2ma^2)\)。</p>
    <p><b>(1) 位置：</b>由对称性 \(\langle x\rangle=a/2\)。直接积分：</p>
    \[
      \langle x^2\rangle
      =\frac2a\int_0^a x^2\sin^2\frac{n\pi x}{a}dx
      =a^2\left(\frac13-\frac{1}{2n^2\pi^2}\right).
    \]
    <p><b>(2) 动量：</b>\(\langle p\rangle=m\dfrac{d\langle x\rangle}{dt}=0\)；</p>
    \[
      \langle p^2\rangle=2mE_n
      =2m\frac{n^2\pi^2\hbar^2}{2ma^2}
      =\left(\frac{n\pi\hbar}{a}\right)^2.
    \]
    <p><b>(3) 不确定度：</b></p>
    \[
      \sigma_x=a\sqrt{\frac1{12}-\frac1{2n^2\pi^2}},\qquad
      \sigma_p=\frac{n\pi\hbar}{a},
    \]
    \[
      \sigma_x\sigma_p
      =\hbar\sqrt{\frac{n^2\pi^2}{12}-\frac12}.
    \]
    <p>随 \(n\) 增大而增大；最接近 \(\hbar/2\) 的是 <b>基态 \(n=1\)</b>（数值约 \(0.568\hbar\)）。</p>
  </article>

  <article class="answer-card">
    <h4>2（12 分）对易子与维里定理</h4>
    <p><b>(1)</b> 对任意 \(f(x)\)：</p>
    \[
      [f(x),p]g=f(-i\hbar g')-(-i\hbar)(fg')'
      =i\hbar f'g,
    \]
    \[
      \boxed{[f(x),p]=i\hbar\frac{df}{dx}}.
    \]
    <p><b>(2)</b></p>
    \[
      [H,x]=\frac1{2m}[p^2,x]
      =\frac1{2m}(p[p,x]+[p,x]p)
      =-\frac{i\hbar}{m}p.
    \]
    <p><b>(3)</b></p>
    \[
      [H,p]=[V,p]
      =V(-i\hbar\partial)-(-i\hbar\partial)(V\cdot)
      =i\hbar V'(x).
    \]
    <p><b>(4) 维里：</b>取 \(Q=xp\)，\(\partial Q/\partial t=0\)，</p>
    \[
      \frac d{dt}\langle xp\rangle
      =\frac{i}{\hbar}\langle[H,xp]\rangle.
    \]
    <p>而</p>
    \[
      [H,xp]=[H,x]p+x[H,p]
      =-\frac{i\hbar}{m}p^2+i\hbar xV',
    \]
    \[
      \frac{i}{\hbar}[H,xp]
      =\frac{p^2}{m}-xV'
      =2T-xV'.
    \]
    <p>因此</p>
    \[
      \boxed{\frac d{dt}\langle xp\rangle
      =2\langle T\rangle-\left\langle x\frac{dV}{dx}\right\rangle}.
    \]
  </article>

  <article class="answer-card">
    <h4>3（14 分）Feynman–Hellmann 定理与谐振子</h4>
    <p><b>(1) 证明：</b>\(H(\lambda)|\psi_n(\lambda)\rangle=E_n(\lambda)|\psi_n(\lambda)\rangle\)。对 \(\lambda\) 求导：</p>
    \[
      (\partial_\lambda H)|\psi_n\rangle
      +H|\partial_\lambda\psi_n\rangle
      =(\partial_\lambda E_n)|\psi_n\rangle
      +E_n|\partial_\lambda\psi_n\rangle.
    \]
    <p>左乘 \(\langle\psi_n|\)，利用 \(\langle\psi_n|H=E_n\langle\psi_n|\) 及归一化，得到</p>
    \[
      \boxed{\frac{\partial E_n}{\partial\lambda}
      =\left\langle\psi_n\left|\frac{\partial H}{\partial\lambda}\right|\psi_n\right\rangle}.
    \]
    <p><b>(2)</b> 谐振子 \(H=\frac{p^2}{2m}+\frac12m\omega^2x^2\)，\(E_n=(n+\frac12)\hbar\omega\)。取 \(\lambda=\omega\)：</p>
    \[
      \frac{\partial H}{\partial\omega}=m\omega x^2=2V,\qquad
      \frac{\partial E_n}{\partial\omega}=\left(n+\frac12\right)\hbar.
    \]
    \[
      \boxed{\langle V\rangle=\frac12E_n}.
    \]
    <p><b>(3)</b> 取 \(\lambda=\hbar\)。动能 \(T=p^2/(2m)=-\hbar^2\partial_x^2/(2m)\)，所以</p>
    \[
      \frac{\partial H}{\partial\hbar}
      =-\frac{\hbar}{m}\partial_x^2=\frac{2T}{\hbar},
      \qquad
      \frac{\partial E_n}{\partial\hbar}
      =\left(n+\frac12\right)\omega.
    \]
    <p>由 FH 定理 \(\partial E/\partial\hbar=\langle 2T/\hbar\rangle\)：</p>
    \[
      \boxed{\langle T\rangle=\frac\hbar2\frac{\partial E_n}{\partial\hbar}
      =\frac12\left(n+\frac12\right)\hbar\omega=\frac12E_n}.
    \]
  </article>
</section>

<section class="exam-sec" id="repeat">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>两卷重复考点：优先背这些</h2></div></div>
  <div class="keybox"><ol class="tight">
    <li><b>三维各向同性谐振子：</b>\(E=(n_x+n_y+n_z+\frac32)\hbar\omega\)，简并度 \(\frac12(n+1)(n+2)\)。</li>
    <li><b>类氢原子：</b>\(E_n(Z)=Z^2E_n(1)\)，\(R(Z)=Z^2R\)；\(n,l,m\) 的取值和简并度。</li>
    <li><b>Ehrenfest：</b>\(d\langle x\rangle/dt=\langle p\rangle/m\)，\(d\langle p\rangle/dt=-\langle\partial_xV\rangle\)；TDSE 的正负号。</li>
    <li><b>自旋：</b>\(S_z\) 本征值、\(S_x\) 概率、\(S_y\) 期望；三重态/单态。</li>
    <li><b>散射：</b>\(d\sigma/d\Omega=|f|^2\)，\(\sigma_{\rm tot}=4\pi/k^2\sum(2l+1)\sin^2\delta_l\)，光学定理。</li>
    <li><b>选择定则：</b>电偶极 \(\Delta l=\pm1\)；\(\Delta m=0,\pm1\)。</li>
    <li><b>一维无限深阱：</b>能级、节点、期望值、展开系数、不确定度。</li>
    <li><b>微扰：</b>非简并一阶 \(E_n^{(1)}=\langle n|H'|n\rangle\)；简并微扰要解久期矩阵。</li>
  </ol></div>
</section>

<section class="exam-sec" id="strategy">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>复习建议</h2></div></div>
  <div class="teacher"><b>怎么用这两份卷子：</b>第一遍按 100 分钟闭卷做，只写“答案+关键步骤”；第二遍对本文，把错题按“概念错/计算错/符号错”分类；第三遍只做重复考点。</div>
  <div class="keybox"><b>最容易丢分的五处：</b>
    <ul class="tight">
      <li>有限深阱/自由粒子/束缚态的区分；</li>
      <li>费米子总波函数的反对称，空间部分和自旋部分会相反；</li>
      <li>角动量对易子的符号；</li>
      <li>简并微扰不能直接用非简并公式；</li>
      <li>散射截面的 \(k\)、\(2l+1\) 和自旋因子。</li>
    </ul>
  </div>
</section>

</main>
<footer class="foot"><span>量子力学 2024A / 2025 真题考点分析与参考答案</span><span><a href="qm_ch4_5_review_handout.html">第4–5章讲义</a> · <a href="qm_ch2_3_derivations.html">详细推导</a> · <a href="outline_qm.html">返回提纲</a></span></footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 2024A / 2025 真题考点分析与参考答案</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学2024A与2025年A卷真题：考点分析、判断题、选择题、填空题、简答题与计算题参考答案和思路详解。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .exam-sec { scroll-margin-top: 78px; margin: 26px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#eef4ff; color:#315d8a; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.25rem; }
  .sec-head p { margin:4px 0 0; color:var(--muted); font-size:.86rem; }
  .exam-table { width:100%; border-collapse:collapse; font-size:.82rem; }
  .exam-table th, .exam-table td { border-bottom:1px solid #e3eee9; padding:7px 8px; vertical-align:top; }
  .exam-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .answer-table td:first-child { width:34px; text-align:center; font-weight:700; }
  .answer-table td:nth-child(2) { width:52px; text-align:center; font-weight:700; color:#1d6d58; }
  .answer-list li { margin:8px 0; line-height:1.7; }
  .answer-card { margin:14px 0; padding:14px 16px; border:1px solid #d7e6df; border-radius:10px; background:#fbfefc; }
  .answer-card h4 { margin:0 0 8px; font-size:1rem; color:#1f5d4d; }
  .tight { margin:4px 0; padding-left:20px; }
  .tight li { margin:5px 0; }
  .keybox { margin:12px 0; padding:12px 14px; border-radius:10px; background:#fffdf3; border:1px solid #ead9a8; }
  .teacher { margin:10px 0; padding:10px 13px; border-radius:9px; background:#eef6ff; border:1px solid #cfe0f4; color:#2f4f6f; font-size:.92rem; line-height:1.65; }
  .table-wrap { overflow-x:auto; }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
