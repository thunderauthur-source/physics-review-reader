# -*- coding: utf-8 -*-
"""Build solutions for the five-question Chapter 9 scattering quiz."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_scattering_quiz_solutions.html"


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
    <div class="crumb"><a href="index.html">物理 · 提纲阅读器</a><span>/</span><a href="outline_qm.html">量子力学</a><span>/</span><span>第九章 散射 · 5题</span></div>
    <p class="kicker">Quantum Mechanics · Scattering Theory</p>
    <h1>量子力学 · 第九章散射<br>五题原题与详解</h1>
    <p class="sub">共 5 题：判断题 10 分、主观题 20+28+20+22 分。包含硬球相移、冲量近似与 Rutherford、球形 δ 壳 Born 近似、Yukawa 积分、光学定理。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="#quiz">五题对照</a>
    </div>
    <div class="hero-meta"><span>5 题</span><span>原题 / 折叠答案</span><span>散射理论</span></div>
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
  <div class="sec-head"><div class="sec-num">00</div><div><h2>题目结构</h2><p>先独立做题，再展开答案。</p></div></div>
  <div class="table-wrap"><table class="exam-table">
    <thead><tr><th>题号</th><th>题型</th><th>分值</th><th>考点</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>判断题</td><td>10</td><td>硬球散射的分波相移</td></tr>
      <tr><td>2</td><td>主观题</td><td>20</td><td>冲量近似与 Rutherford 公式的小角极限</td></tr>
      <tr><td>3</td><td>主观题</td><td>28</td><td>球形 δ 壳的低能/任意能量 Born 近似</td></tr>
      <tr><td>4</td><td>主观题</td><td>20</td><td>Yukawa 势 Born 近似中的积分</td></tr>
      <tr><td>5</td><td>主观题</td><td>22</td><td>分波展开与光学定理</td></tr>
    </tbody>
  </table></div>
  <div class="toolbar"><button class="btn-mini" data-toggle-quiz="open">展开全部答案</button><button class="btn-mini" data-toggle-quiz="close">收起全部答案</button></div>
</section>

<section class="exam-sec" id="q1">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>第1题 · 硬球散射的分波相移</h2><p>判断题 · 10 分</p></div></div>
  ''' + card('1', '硬球边界条件', r'''
<p>对于硬球散射，分波相移</p>
\[
  \delta_l=\arctan\frac{j_l(ka)}{n_l(ka)}.
\]
<p>（正确 / 错误）</p>''', r'''
<p><b>答案：正确（按 \(\tan\delta_l\) 的意义，相位定义模 \(\pi\)）。</b></p>
<p>硬球势：\(V=\infty\)（\(r\lt a\)），\(V=0\)（\(r\gt a\)）。球外径向解取</p>
\[
  R_l(r)=A\left[j_l(kr)\cos\delta_l-n_l(kr)\sin\delta_l\right].
\]
<p>硬球边界要求 \(R_l(a)=0\)：</p>
\[
  j_l(ka)\cos\delta_l-n_l(ka)\sin\delta_l=0,
\]
\[
  \Longrightarrow\quad
  \boxed{\tan\delta_l=\frac{j_l(ka)}{n_l(ka)}}.
\]
<p>因此写成 \(\delta_l=\arctan[j_l(ka)/n_l(ka)]\) 是对的；注意 \(\arctan\) 只给出主值，实际相移可差 \(\pi\) 的整数倍，这不影响 \(e^{i\delta_l}\sin\delta_l\) 与截面。</p>
''') + r'''
</section>

<section class="exam-sec" id="q2">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>第2题 · 冲量近似下的 Rutherford 散射</h2><p>主观题 · 20 分</p></div></div>
  ''' + card('2', '小角冲量近似', r'''
<p>在用冲量近似下计算卢瑟福散射的 \(\theta\)（作为碰撞参量的函数）。并证明在适当极限下所得到的结果与精确表达式</p>
\[
  b=\frac{q_1q_2}{8\pi\epsilon_0E}\cot\frac{\theta}{2}
\]
<p>一致。</p>''', r'''
<p>设入射粒子电荷 \(q_1\)、质量 \(m\)、速度 \(v\)、能量 \(E=\frac12mv^2\)，靶电荷 \(q_2\)，碰撞参量 \(b\)。取直线轨道</p>
\[
  x=vt,\qquad y=b.
\]
<p>Coulomb 力</p>
\[
  F=\frac{q_1q_2}{4\pi\epsilon_0}\frac{1}{x^2+y^2},
  \qquad
  F_\perp=\frac{q_1q_2}{4\pi\epsilon_0}\frac{b}{(b^2+v^2t^2)^{3/2}}.
\]
<p>垂直方向冲量：</p>
\[
  \Delta p_\perp
  =\int_{-\infty}^{\infty}F_\perp dt
  =\frac{q_1q_2b}{4\pi\epsilon_0}
  \int_{-\infty}^{\infty}\frac{dt}{(b^2+v^2t^2)^{3/2}}
  =\frac{q_1q_2}{4\pi\epsilon_0}\frac{2}{vb}.
\]
<p>小角近似：\(\theta\approx\Delta p_\perp/p\)，\(p=mv\)，\(E=\frac12mv^2\)：</p>
\[
  \theta\approx
  \frac{2q_1q_2}{4\pi\epsilon_0m v^2b}
  =\frac{q_1q_2}{4\pi\epsilon_0Eb}.
\]
<p>所以冲量近似给出</p>
\[
  \boxed{\theta\approx\frac{q_1q_2}{4\pi\epsilon_0Eb}}
\]
<p>或等价地 \(b\approx q_1q_2/(4\pi\epsilon_0E\theta)\)。</p>
<p>精确 Rutherford 关系为</p>
\[
  b=\frac{q_1q_2}{8\pi\epsilon_0E}\cot\frac{\theta}{2}.
\]
<p>在<b>小角极限</b> \(\theta\ll1\) 下，\(\cot(\theta/2)\approx2/\theta\)，于是</p>
\[
  b\approx
  \frac{q_1q_2}{8\pi\epsilon_0E}\cdot\frac{2}{\theta}
  =\frac{q_1q_2}{4\pi\epsilon_0E\theta},
\]
<p>与冲量近似完全一致。冲量近似成立的条件就是偏转小、\(b\) 大，因此对应精确式的 \(\theta\to0\) 极限。</p>
''') + r'''
</section>

<section class="exam-sec" id="q3">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>第3题 · 球形 δ 函数壳的 Born 近似</h2><p>主观题 · 28 分</p></div></div>
  ''' + card('3', 'δ 壳的低能与任意能量', r'''
<p>考虑球形 \(\delta\) 函数壳的低能散射：</p>
\[
  V(r)=\alpha\delta(r-a),
\]
<p>其中 \(\alpha,a\) 是常数。</p>
<p><b>a.</b> 在低能玻恩近似下，计算散射振幅 \(f(\theta)\)、微分截面 \(D(\theta)\) 以及总截面 \(\sigma\)。</p>
<p><b>b.</b> 利用玻恩近似，计算任意能量情况下的 \(f(\theta)\)。</p>''', r'''
<p>Born 近似：</p>
\[
  f(\theta)=-\frac{m}{2\pi\hbar^2}\int e^{-i\mathbf q\cdot\mathbf r}V(r)d^3r,
  \qquad
  q=2k\sin\frac{\theta}{2}.
\]
<p>对球形势：</p>
\[
  \int e^{-i\mathbf q\cdot\mathbf r}V(r)d^3r
  =\frac{4\pi}{q}\int_0^\infty rV(r)\sin(qr)dr.
\]
<p>代入 \(V=\alpha\delta(r-a)\)：</p>
\[
  \int_0^\infty r\alpha\delta(r-a)\sin(qr)dr
  =\alpha a\sin(qa),
\]
\[
  \boxed{f(\theta)
  =-\frac{2ma\alpha}{\hbar^2}\frac{\sin(qa)}{q}},
  \qquad
  q=2k\sin\frac{\theta}{2}.
\]
<p><b>a. 低能极限：</b>\(ka\ll1\)，此时 \(qa\ll1\)，\(\sin(qa)/(q)\to a\)：</p>
\[
  \boxed{f(\theta)\approx-\frac{2ma^2\alpha}{\hbar^2}}
\]
<p>与角度无关，s 波占主导。因此</p>
\[
  \boxed{D(\theta)=|f(\theta)|^2
  =\frac{4m^2a^4\alpha^2}{\hbar^4}}
\]
\[
  \boxed{\sigma=4\pi D(\theta)
  =\frac{16\pi m^2a^4\alpha^2}{\hbar^4}}.
\]
<p><b>b. 任意能量：</b>保留完整 Born 结果：</p>
\[
  \boxed{f(\theta)
  =-\frac{2ma\alpha}{\hbar^2}\frac{\sin[2ka\sin(\theta/2)]}
  {2ka\sin(\theta/2)}}.
\]
<p>若需要，任意能量下的微分截面为 \(d\sigma/d\Omega=|f(\theta)|^2\)。Born 近似要求势足够弱；低能部分还用了 \(ka\ll1\)。</p>
''') + r'''
</section>

<section class="exam-sec" id="q4">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>第4题 · Yukawa 势的 Born 积分</h2><p>主观题 · 20 分</p></div></div>
  ''' + card('4', '计算指数正弦积分', r'''
<p>汤川散射中：</p>
\[
  V(r)=\beta\frac{e^{-\mu r}}{r},
\]
<p>其中 \(\beta,\mu\) 为常数。玻恩近似给出：</p>
\[
  f(\theta)\simeq-\frac{2m\beta}{\hbar^2\kappa}
  \int_0^{+\infty}e^{-\mu r}\sin(\kappa r)dr.
\]
<p>计算上式中的积分。</p>''', r'''
<p>用标准积分</p>
\[
  \boxed{\int_0^\infty e^{-\mu r}\sin(\kappa r)dr
  =\frac{\kappa}{\mu^2+\kappa^2}}
  \qquad(\mu\gt0).
\]
<p>证明：取</p>
\[
  \int_0^\infty e^{-\mu r}e^{i\kappa r}dr
  =\frac{1}{\mu-i\kappa}
  =\frac{\mu+i\kappa}{\mu^2+\kappa^2}.
\]
<p>取虚部即得 \(\kappa/(\mu^2+\kappa^2)\)。</p>
<p>代入：</p>
\[
  \boxed{f(\theta)
  \simeq-\frac{2m\beta}{\hbar^2}\frac{1}{\mu^2+\kappa^2}}.
\]
<p>其中 \(\kappa=2k\sin(\theta/2)\) 是动量转移大小。微分截面为</p>
\[
  \frac{d\sigma}{d\Omega}\simeq
  \frac{4m^2\beta^2}{\hbar^4(\mu^2+\kappa^2)^2}.
\]
''') + r'''
</section>

<section class="exam-sec" id="q5">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>第5题 · 分波展开与光学定理</h2><p>主观题 · 22 分</p></div></div>
  ''' + card('5', '向前振幅的虚部', r'''
<p>利用：</p>
\[
  f(\theta)=\frac1k\sum_{l=0}^{+\infty}(2l+1)e^{i\delta_l}\sin\delta_lP_l(\cos\theta),
\]
\[
  \sigma=\frac{4\pi}{k^2}\sum_{l=0}^{+\infty}(2l+1)\sin^2\delta_l,
\]
<p>证明光学原理，它将总截面和向前散射振幅的虚部联系起来：</p>
\[
  \boxed{\sigma=\frac{4\pi}{k}\operatorname{Im}f(0)}.
\]''', r'''
<p>在向前方向 \(\theta=0\)，有 \(P_l(1)=1\)，所以</p>
\[
  f(0)=\frac1k\sum_{l=0}^{\infty}(2l+1)e^{i\delta_l}\sin\delta_l.
\]
<p>取虚部：</p>
\[
  \operatorname{Im}f(0)
  =\frac1k\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l,
\]
<p>因为</p>
\[
  e^{i\delta_l}\sin\delta_l
  =\sin\delta_l\cos\delta_l+i\sin^2\delta_l.
\]
<p>因此</p>
\[
  \frac{4\pi}{k}\operatorname{Im}f(0)
  =\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l
  =\boxed{\sigma}.
\]
<p>这就是光学定理；它对有弹性散射、无吸收时也成立，是概率守恒（幺正性）的体现。</p>
''') + r'''
</section>

<section class="exam-sec" id="notes">
  <div class="sec-head"><div class="sec-num">06</div><div><h2>说明</h2></div></div>
  <div class="keybox"><ul class="tight">
    <li>第1题中的 \(\arctan\) 只取主值；实际相移定义模 \(\pi\)，不影响 \(e^{i\delta_l}\sin\delta_l\) 和截面。</li>
    <li>第2题冲量近似只在 \(\theta\ll1\)（大碰撞参量）时成立；与精确 Rutherford 式的小角极限一致。</li>
    <li>第3题 Born 近似要求势足够弱；低能结果还用了 \(ka\ll1\)。δ 壳属于奇异势，Born 结果作为“弱耦合/形式计算”理解。</li>
    <li>第4题 \(\kappa=2k\sin(\theta/2)\) 是动量转移的大小。</li>
  </ul></div>
</section>
</main>
<footer class="foot"><span>量子力学 · 第九章散射 5 题</span><span><a href="outline_qm.html">返回提纲</a> · <a href="homework_solutions.html">作业中心</a></span></footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 · 第九章散射 5 题 · 原题与详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学第九章散射五题：硬球相移、Rutherford 冲量近似、球形δ壳Born近似、Yukawa积分、光学定理。">',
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
