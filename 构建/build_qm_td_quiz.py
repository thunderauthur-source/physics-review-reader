# -*- coding: utf-8 -*-
"""Build solutions for the five-question time-dependent/radiation quiz."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_time_dependent_quiz_solutions.html"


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


def card(num, title, orig, ans):
    return f'''
<article class="exam-q" data-paper="quiz">
  <div class="qhead"><span class="qnum">第 {num} 题</span><span class="qtitle">{title}</span></div>
  <div class="qa-grid">
    <div class="qa-orig"><span class="qa-tag">原题</span>{orig}</div>
    <div class="qa-ans"><details class="ans-fold"><summary>显示答案与详解</summary><div class="ans-body">{ans}</div></details></div>
  </div>
</article>'''


body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb"><a href="index.html">物理 · 提纲阅读器</a><span>/</span><a href="outline_qm.html">量子力学</a><span>/</span><span>含时微扰与辐射 · 5题</span></div>
    <p class="kicker">Quantum Mechanics · Time-Dependent Perturbation &amp; Radiation</p>
    <h1>量子力学 · 含时微扰与辐射<br>五题原题与详解</h1>
    <p class="sub">共 5 题：单选题 12 分、主观题 24+22+20+22 分。左栏原题，右栏折叠答案。包含二能级一阶跃迁、均匀势场的整体相位、氢原子 Stark 矩阵元、半衰期、自发辐射与热激发射竞争。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="#quiz">五题对照</a>
    </div>
    <div class="hero-meta"><span>5 题</span><span>原题 / 折叠答案</span><span>含时微扰</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="导航">
  <div class="quicknav-in">
    <span class="qn-label">题目</span>
    <a class="qlink" href="#quiz">五题对照</a>
    <a class="qlink" href="#q1">第1题</a>
    <a class="qlink" href="#q2">第2题</a>
    <a class="qlink" href="#q3">第3题</a>
    <a class="qlink" href="#q4">第4题</a>
    <a class="qlink" href="#q5">第5题</a>
    <a class="qlink" href="#notes">说明</a>
  </div>
</nav>

<main class="page">
<section class="exam-sec" id="quiz">
  <div class="sec-head"><div class="sec-num">00</div><div><h2>题目结构</h2><p>先按题号独立完成，再展开答案。</p></div></div>
  <div class="table-wrap"><table class="exam-table">
    <thead><tr><th>题号</th><th>题型</th><th>分值</th><th>考点</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>单选题</td><td>12</td><td>二能级系统含时微扰的一阶振幅</td></tr>
      <tr><td>2</td><td>主观题</td><td>24</td><td>均匀含时势场、整体相位、与一阶微扰比较</td></tr>
      <tr><td>3</td><td>主观题</td><td>22</td><td>氢原子 \(n=1\leftrightarrow n=2\) 的 Stark 矩阵元与宇称</td></tr>
      <tr><td>4</td><td>主观题</td><td>20</td><td>半衰期与寿命</td></tr>
      <tr><td>5</td><td>主观题</td><td>22</td><td>自发辐射与热激发射的竞争、Einstein 系数</td></tr>
    </tbody>
  </table></div>
  <div class="toolbar"><button class="btn-mini" data-toggle-quiz="open">展开全部答案</button><button class="btn-mini" data-toggle-quiz="close">收起全部答案</button></div>
</section>

<section class="exam-sec" id="q1">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>第1题 · 二能级系统的一阶跃迁振幅</h2><p>单选题 · 12 分</p></div></div>
  ''' + card('1', '一阶振幅 A 还是 B？', r'''
<p>在一般情况下 \(c_a(0)=a,\ c_b(0)=b\)，对于二能级系统</p>
\[
  \dot c_a=-\frac{i}{\hbar}H'_{ab}e^{-i\omega_0t}c_b,
  \qquad
  \dot c_b=-\frac{i}{\hbar}H'_{ba}e^{i\omega_0t}c_a.
\]
<p>则一阶修正为（　）</p>
<div class="options">
  <div class="opt">(A) \(\displaystyle c_a^{(1)}(t)=a-\frac{iab}{\hbar}\int_0^t H'_{ab}(t')e^{i\omega_0t'}dt'\)</div>
  <div class="opt">(B) \(\displaystyle c_a^{(1)}(t)=a-\frac{ia}{\hbar}\int_0^t H'_{ab}(t')e^{i\omega_0t'}dt'\)</div>
  <div class="opt">(C) \(\displaystyle c_a^{(1)}(t)=a-\frac{ib}{\hbar}\int_0^t H'_{ab}(t')e^{-i\omega_0t'}dt'\)</div>
  <div class="opt">(D) \(\displaystyle c_a^{(1)}(t)=a-\frac{ib}{\hbar}\int_0^t H'_{ab}(t')e^{i\omega_0t'}dt'\)</div>
</div>''', r'''
<p><b>答案：C。</b></p>
<p>把 \(c_a=c_a^{(0)}+c_a^{(1)}+\cdots\)，\(c_b=c_b^{(0)}+c_b^{(1)}+\cdots\) 代入，零阶 \(c_b^{(0)}=b\)，于是</p>
\[
  \dot c_a^{(1)}
  =-\frac{i}{\hbar}H'_{ab}(t)e^{-i\omega_0t}\,b.
\]
<p>积分并用 \(c_a^{(1)}(0)=0\)：</p>
\[
  \boxed{c_a^{(1)}(t)
  =a-\frac{ib}{\hbar}\int_0^t H'_{ab}(t')e^{-i\omega_0t'}dt'}.
\]
<p>逐项看选项：</p>
<div class="opt-detail">
  <div class="opt-row"><span class="opt-key">A</span><div>把初始振幅写成了 \(ab\)；一阶展开时外部应保留 \(c_b^{(0)}=b\)，不是乘积 \(ab\)。</div></div>
  <div class="opt-row"><span class="opt-key">B</span><div>少了初始振幅 \(b\)；若 \(c_b(0)=b\)，一阶项正比于 \(b\)。</div></div>
  <div class="opt-row picked"><span class="opt-key">C</span><div>正确，指数为 \(e^{-i\omega_0t}\)，系数为 \(ib/\hbar\)。</div></div>
  <div class="opt-row"><span class="opt-key">D</span><div>指数符号写反，应为 \(e^{-i\omega_0t}\)，不是 \(e^{i\omega_0t}\)。</div></div>
</div>
<p>同理，\(c_b\) 的一阶项为</p>
\[
  c_b^{(1)}(t)=b-\frac{ia}{\hbar}\int_0^tH'_{ba}(t')e^{i\omega_0t'}dt'.
\]
''') + r'''
</section>

<section class="exam-sec" id="q2">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>第2题 · 无限深势阱底部整体抬升</h2><p>主观题 · 24 分</p></div></div>
  ''' + card('2', '均匀含时势场：只有整体相位', r'''
<p>一个粒子开始时处在无限深方势阱的第 \(N\) 能态。现在势阱的底部暂时上升（可能是水漏在里面，然后再排干），因此里面是含时的均匀势：\(V_0(t)\)，且 \(V_0(0)=V_0(T)=0\)。</p>
<p>(a) 利用式 9.82 严格求解 \(c_m(t)\)，并证明波函数的相位发生了改变，但没有跃迁发生。用 \(V_0(t)\) 表示出相位的变化 \(\phi(T)\)。</p>
<p>(b) 用一阶微扰理论重做，并比较结果。</p>
<p class="small-note">注：这与无限深方势阱没关系，当势能增加一个常量（对 \(x\) 而言，不是对 \(t\)），我们会得到同样的结果。与习题 1.8 的结果比较一下。</p>''', r'''
<p><b>a. 严格解：</b>在势阱内部，\(H'=V_0(t)\) 与 \(x\) 无关，因此</p>
\[
  H'_{mn}=\langle m|V_0(t)|n\rangle=V_0(t)\delta_{mn}.
\]
<p>利用式(9.82)（本题所给耦合方程）</p>
\[
  \dot c_m=-\frac{i}{\hbar}\sum_n c_nH'_{mn}e^{i(E_m-E_n)t/\hbar},
\]
<p>代入后：</p>
\[
  \dot c_m=-\frac{i}{\hbar}\sum_n c_nV_0(t)\delta_{mn}e^{i(E_m-E_n)t/\hbar}
  =-\frac{i}{\hbar}V_0(t)c_m.
\]
<p>对每个 \(m\) 分别积分：</p>
\[
  c_m(t)=c_m(0)\exp\left[-\frac{i}{\hbar}\int_0^tV_0(t')dt'\right].
\]
<p>初始只有 \(c_N(0)=1\)，其余为零，所以</p>
\[
  c_N(t)=e^{-i\phi(t)},\qquad c_m(t)=0\quad(m\ne N),
\]
\[
  \boxed{\phi(T)=\frac1\hbar\int_0^T V_0(t')dt'}.
\]
<p>到 \(T\) 时刻（\(V_0(T)=0\) 只表示势场面回到零，不表示相位回零）：</p>
\[
  c_N(T)=e^{-i\phi(T)},\qquad c_m(T)=0\quad(m\ne N).
\]
<p>波函数为</p>
\[
  \Psi(x,t)=e^{-i\phi(t)}e^{-iE_Nt/\hbar}\psi_N(x).
\]
<p>整体相位改变了，但 \(|\Psi|^2=|\psi_N|^2\) 不变；对 \(m\ne N\)，\(|c_m|^2=0\)，<b>没有跃迁</b>。</p>
<p><b>b. 一阶微扰：</b>由</p>
\[
  c_N^{(1)}(T)=-\frac{i}{\hbar}\int_0^T H'_{NN}(t')dt'
  =-\frac{i}{\hbar}\int_0^T V_0(t')dt'=-i\phi(T),
\]
\[
  c_m^{(1)}(T)=0\quad(m\ne N).
\]
<p>所以一阶近似为 \(c_N(T)\approx1-i\phi(T)\)，其余为零；与严格解</p>
\[
  e^{-i\phi(T)}=1-i\phi(T)-\frac12\phi(T)^2+\cdots
\]
<p>比较，二者到一阶完全一致；严格解只是把相位指数化，仍然没有跃迁。空间均匀势场只改变整体相位，是规范相位，不产生可观测效应。这与习题 1.8 中“势能加一个空间常数只改变整体相位”的结论一致。</p>
<h4>补充：归一化条件与“留在初态”的概率</h4>
<p>题图上方的补充问题是：若 \(\sum_m|c_m(t)|^2=1\)，要计算仍留在初始态 \(\psi_N\) 的概率，应该用哪一个？</p>
\[
  P_N(t)=|c_N(t)|^2
  \quad\text{还是}\quad
  1-\sum_{m\ne N}|c_m(t)|^2\;?
\]
<p><b>结论：在精确、完备的意义下两者相等；实际计算与一阶微扰中，优先直接用 \(\boxed{|c_N(t)|^2}\)。</b></p>
<p>理由：</p>
<ol class="tight">
  <li>若 \(\sum_m|c_m|^2=1\) 严格成立且求和对所有态完备，则 \( |c_N|^2=1-\sum_{m\ne N}|c_m|^2\)，两式等价。</li>
  <li>但当跃迁概率很小（微扰论中通常 \(O(H'^2)\)）时，\(1-\sum\) 是从 1 中减去接近 0 的数；若再用近似系数、截断求和或四舍五入，容易产生<b>相消误差</b>，丢掉有效数字。</li>
  <li>若只保留少数低能态，\(\sum_{m\ne N}\) 是不完备的，\(1-\sum\) 会把遗漏的跃迁概率错误地算进“仍留在初态”。</li>
  <li>一阶微扰中 \(c_N^{(1)}\) 与 \(c_m^{(1)}\) 的阶数不同；直接算 \(c_N\) 更符合“留在初态”的物理定义，也不依赖概率求和的人为截断。</li>
</ol>
<p>因此，对于“仍停留在 \(\psi_N\)”的概率，推荐使用 \(\boxed{|c_N(t)|^2}\)；\(1-\sum_{m\ne N}|c_m(t)|^2\) 更适合作为归一化检查或校验，而不是数值上的主公式。</p>
''') + r'''
</section>

<section class="exam-sec" id="q3">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>第3题 · 氢原子 \(n=1\) 到 \(n=2\) 的 Stark 矩阵元</h2><p>主观题 · 22 分</p></div></div>
  ''' + card('3', '四个矩阵元与五条对角为零', r'''
<p>一个氢原子放置在含时电场 \(\mathbf E=E(t)\hat k\) 中，计算微扰 \(H'=eEz\) 在基态（\(n=1\)）与（四重简并的）第一激发态（\(n=2\)）之间的四个矩阵元 \(H'_{ij}\)。并且证明对于所有的五个态 \(H'_{ii}=0\)。</p>''', r'''
<p>取 \(n=2\) 的四个轨道态为</p>
\[
  |200\rangle,\quad |211\rangle,\quad |210\rangle,\quad |21,-1\rangle,
\]
<p>基态为 \(|100\rangle\)。微扰 \(H'=eE(t)z\)，所以</p>
\[
  H'_{100,n}=eE(t)\langle100|z|n\rangle.
\]
<p><b>(1) \(1s\to2s\)：</b>两者空间宇称都是偶，\(z\) 是奇算符：</p>
\[
  \langle200|z|100\rangle=0.
\]
<p><b>(2) \(1s\to2p,m=\pm1\)：</b>方位角部分是 \(e^{\pm i\phi}\)，</p>
\[
  \int_0^{2\pi}e^{\pm i\phi}d\phi=0
  \quad\Longrightarrow\quad
  \langle21,\pm1|z|100\rangle=0.
\]
<p><b>(3) \(1s\to2p,m=0\)：</b>这是唯一非零的矩阵元。用</p>
\[
  \psi_{100}=\frac1{\sqrt{\pi a_0^3}}e^{-r/a_0},
  \qquad
  \psi_{210}=\frac{1}{4\sqrt{2\pi}a_0^{3/2}}\frac r{a_0}e^{-r/2a_0}\cos\theta.
\]
<p>则</p>
\[
  \langle210|z|100\rangle
  =\int r^3R_{21}R_{10}dr
  \int Y_{10}^*\cos\theta\,Y_{00}d\Omega
  =\frac{256}{243\sqrt2}a_0.
\]
<p>因此四个矩阵元为</p>
\[
  \boxed{
  \begin{aligned}
  H'_{100,200}&=0,\\
  H'_{100,211}&=0,\\
  H'_{100,210}&=eE(t)\frac{256}{243\sqrt2}a_0,\\
  H'_{100,21,-1}&=0.
  \end{aligned}}
\]
<p><b>五个对角元都为零：</b>\(z\) 是奇宇称，而 \(|100\rangle,|200\rangle,|21m\rangle\) 的对角矩阵元都要求同一态与自身做奇宇称积分：</p>
\[
  \langle nlm|z|nlm\rangle=0
\]
<p>对 \(1s,2s,2p_{m=-1,0,1}\) 全部成立。因此五个态 \(H'_{ii}=0\)。</p>
<p>说明：本题的 \(E(t)\) 是含时电场；空间矩阵元只出现 \(eE(t)\) 因子。若继续做一阶含时跃迁，非零耦合只会从 \(1s\) 连到 \(2p_0\)。</p>
''') + r'''
</section>

<section class="exam-sec" id="q4">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>第4题 · 半衰期与寿命</h2><p>主观题 · 20 分</p></div></div>
  ''' + card('4', '指数衰减', r'''
<p>激发态的半衰期（\(t_{1/2}\)）是在较大样品中有半数原子跃迁到低能所需要的时间。求 \(t_{1/2}\) 与寿命 \(\tau\) 的关系。</p>''', r'''
<p>粒子数按指数衰减：</p>
\[
  N(t)=N_0e^{-t/\tau}.
\]
<p>半衰期定义为</p>
\[
  N(t_{1/2})=\frac{N_0}{2}
  \quad\Longrightarrow\quad
  e^{-t_{1/2}/\tau}=\frac12.
\]
<p>取对数：</p>
\[
  \boxed{t_{1/2}=\tau\ln2}.
\]
<p>所以半衰期是寿命的 \(\ln2\approx0.693\) 倍；寿命是半衰期的 \(1/\ln2\approx1.443\) 倍。</p>
''') + r'''
</section>

<section class="exam-sec" id="q5">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>第5题 · 自发辐射与热激发射的竞争</h2><p>主观题 · 22 分</p></div></div>
  ''' + card('5', 'Einstein 系数与频率分界', r'''
<p>作为向下跃迁的机制，自发发射和热激发射（对于黑体辐射来讲受激发射就是辐射源）存在竞争。证明在室温时（\(T=300\mathrm K\)），当频率在 \(5\times10^{12}\mathrm{Hz}\) 以下时，热激发射占主导；频率在 \(5\times10^{12}\mathrm{Hz}\) 以上时，自发辐射占主导。对于可见光，哪一种发射机制占主导地位？</p>''', r'''
<p>设高、低能级为 2、1。自发辐射率为 \(A_{21}N_2\)，热辐射（受激发射）率为 \(B_{21}N_2\rho(\nu)\)。对黑体辐射</p>
\[
  \rho(\nu)=\frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT}-1}.
\]
<p>Einstein 关系给出</p>
\[
  \frac{A_{21}}{B_{21}}=\frac{8\pi h\nu^3}{c^3}.
\]
<p>因此热激发射与自发辐射之比为</p>
\[
  \frac{B_{21}\rho(\nu)}{A_{21}}
  =\frac{1}{e^{h\nu/k_BT}-1}.
\]
<p>热激发射占主导要求</p>
\[
  e^{h\nu/k_BT}-1\lt1
  \quad\Longleftrightarrow\quad
  h\nu\lt k_BT\ln2.
\]
<p>临界频率</p>
\[
  \nu_c=\frac{k_BT\ln2}{h}
  =\frac{(1.381\times10^{-23})(300)(0.693)}{6.626\times10^{-34}}
  \approx4.33\times10^{12}\,\mathrm{Hz}.
\]
<p><b>与题面 5×10¹² Hz 的比较：</b>严格由 \(e^{x}-1=1\) 得到的临界值是 \(4.33\times10^{12}\) Hz；题面写 \(5\times10^{12}\) Hz 是数量级近似。在 \(5\times10^{12}\) Hz 处，\(h\nu/k_BT\approx0.80\)，比值</p>
\[
  \frac{B\rho}{A}=\frac{1}{e^{0.8}-1}\approx1.23,
\]
<p>仍略大于 1；在 \(4.33\times10^{12}\) Hz 上下才严格切换。因此可将题面的 \(5\times10^{12}\) Hz 理解为“约 \(5\times10^{12}\) Hz 的过渡区”。</p>
<p>对于可见光，\(\nu\sim5\times10^{14}\,\mathrm{Hz}\)，有</p>
\[
  \frac{h\nu}{k_BT}\sim80,
  \qquad
  \frac{B\rho}{A}\sim e^{-80}\ll1,
\]
<p>所以<b>自发辐射绝对占主导</b>。</p>
''') + r'''
</section>

<section class="exam-sec" id="notes">
  <div class="sec-head"><div class="sec-num">06</div><div><h2>说明</h2></div></div>
  <div class="keybox"><ul class="tight">
    <li>第2题原文按教材习题 9.17 补全：势阱内均匀含时势 \(V_0(t)\)，且 \(V_0(0)=V_0(T)=0\)；解题只依赖 \(H'=V_0(t)\mathbf 1\)，与势阱具体形状无关。</li>
    <li>第3题只计算 \(n=1\) 与四个 \(n=2\) 轨道态之间的矩阵元；不计自旋时 \(n=2\) 四重简并。</li>
    <li>第5题题面的 \(5\times10^{12}\) Hz 与严格临界值 \(4.33\times10^{12}\) Hz 有约 15% 的差别，文中同时给出严格推导和题面近似。</li>
  </ul></div>
</section>
</main>
<footer class="foot"><span>量子力学 · 含时微扰与辐射 5 题</span><span><a href="outline_qm.html">返回提纲</a> · <a href="homework_solutions.html">作业中心</a></span></footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 · 含时微扰与辐射 5 题 · 原题与详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学含时微扰与辐射五题：二能级跃迁振幅、均匀势场整体相位、氢原子Stark矩阵元、半衰期、自发辐射与热激发射竞争。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .exam-sec { scroll-margin-top: 78px; margin: 26px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#eef4ff; color:#315d8a; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.22rem; }
  .sec-head p { margin:4px 0 0; color:var(--muted); font-size:.84rem; }
  .exam-table { width:100%; border-collapse:collapse; font-size:.84rem; }
  .exam-table th, .exam-table td { border-bottom:1px solid #e3eee9; padding:7px 8px; vertical-align:top; }
  .exam-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .toolbar { display:flex; gap:8px; flex-wrap:wrap; margin:8px 0 14px; }
  .btn-mini { border:1px solid #cddfd8; background:#f3fbf7; color:#1f6654; border-radius:7px; padding:6px 11px; font-size:.82rem; cursor:pointer; }
  .btn-mini:hover { background:#e4f5ed; }
  .exam-q { border:1px solid #dbe8e3; border-left:3px solid #2c9a7e; border-radius:10px; margin:12px 0; background:#fff; overflow:hidden; }
  .qhead { display:flex; gap:9px; align-items:baseline; padding:9px 13px; background:#f7fcfa; border-bottom:1px solid #e5f0eb; }
  .qnum { font-size:.78rem; font-weight:800; color:#236c59; background:#e4f5ed; padding:2px 7px; border-radius:5px; white-space:nowrap; }
  .qtitle { font-size:.9rem; font-weight:700; color:#2d3b3b; }
  .qhead .qnum { width:auto; height:auto; min-width:0; display:inline-block; border-radius:5px; font-family:inherit; line-height:1.45; flex:0 0 auto; }
  .qa-grid { display:grid; grid-template-columns:minmax(0, .92fr) minmax(0, 1.08fr); }
  .qa-orig { padding:11px 13px; border-right:1px dashed #dcebe5; }
  .qa-ans { padding:11px 13px; background:#fcfefd; }
  .qa-tag { display:inline-block; font-size:.72rem; font-weight:700; color:#7b6a3c; background:#fff5d9; border:1px solid #efdfb6; border-radius:4px; padding:1px 6px; margin-bottom:6px; }
  .qa-orig p, .qa-ans p { font-size:.9rem; line-height:1.7; }
  .options { margin-top:6px; display:grid; gap:3px; font-size:.88rem; }
  .opt { padding:3px 0; color:#2d3b3b; }
  .opt-detail { margin-top:10px; padding-top:9px; border-top:1px dashed #dcebe5; display:grid; gap:7px; }
  .opt-row { display:flex; gap:8px; align-items:flex-start; font-size:.84rem; line-height:1.65; color:#2d3b3b; }
  .opt-key { flex:0 0 auto; display:inline-flex; align-items:center; justify-content:center; width:20px; height:20px; border-radius:50%; background:#f0f4f2; color:#52605d; font-size:.72rem; font-weight:800; }
  .opt-row.picked .opt-key { background:#dcf4e8; color:#1a6a52; }
  .opt-row.picked { color:#175c48; }
  .ans-fold > summary { cursor:pointer; color:#1f6d59; font-weight:700; font-size:.86rem; list-style:none; padding:4px 0; }
  .ans-fold > summary::-webkit-details-marker { display:none; }
  .ans-fold > summary::before { content:'▸'; margin-right:6px; }
  .ans-fold[open] > summary::before { content:'▾'; }
  .ans-body { margin-top:8px; padding-top:8px; border-top:1px dashed #dcebe5; }
  .ans-body p { font-size:.88rem; line-height:1.7; }
  .keybox { margin:12px 0; padding:12px 14px; border-radius:10px; background:#fffdf3; border:1px solid #ead9a8; }
  .tight { margin:4px 0; padding-left:20px; }
  .tight li { margin:5px 0; }
  .table-wrap { overflow-x:auto; }
  @media (max-width:900px) { .qa-grid { grid-template-columns:1fr; } .qa-orig { border-right:0; border-bottom:1px dashed #dcebe5; } }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
js = r'''
<script>
(function(){
  document.querySelectorAll('[data-toggle-quiz]').forEach(function(btn){
    btn.addEventListener('click', function(){
      var open = btn.getAttribute('data-toggle-quiz') === 'open';
      document.querySelectorAll('details.ans-fold').forEach(function(d){ d.open = open; });
    });
  });
})();
</script>
'''
out = prefix + body + suffix
out = out.replace("</body>", js + "\n</body>", 1)
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
