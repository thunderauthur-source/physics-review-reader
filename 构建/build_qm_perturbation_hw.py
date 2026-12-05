# -*- coding: utf-8 -*-
"""Build the four-question perturbation-theory homework solutions page."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_perturbation_hw_solutions.html"


def inline_katex(page: str) -> str:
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
    page = page.replace('<script src="katex/katex.min.js"></script>', "<script>" + (kdir / "katex.min.js").read_text(encoding="utf-8") + "</script>", 1)
    page = page.replace('<script src="katex/contrib/auto-render.min.js"></script>', "<script>" + (kdir / "contrib" / "auto-render.min.js").read_text(encoding="utf-8") + "</script>", 1)
    return page


def card(num, title, tag, problem, idea, steps, result, pitfall):
    step_html = "".join(
        f'<li><div class="step-title">{t}</div><div class="step-body">{b}</div></li>'
        for t, b in steps
    )
    return f'''
<article class="qcard" id="q{num}">
  <div class="qhead">
    <div class="qnum">{num}</div>
    <h2>{title}</h2>
    <span class="tag">{tag}</span>
  </div>
  <div class="qbody">
    <div class="problem"><span class="problem-label">题目</span>{problem}</div>
    <div class="callout gold"><b>思路：</b>{idea}</div>
    <ol class="steps">{step_html}</ol>
    <div class="result"><span class="result-label">结果</span>{result}</div>
    <div class="callout pink"><b>易错点：</b>{pitfall}</div>
  </div>
</article>
'''


body = r'''
<body>

<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>简并/非简并微扰</span>
    </div>
    <p class="kicker">Quantum Mechanics · Perturbation Theory</p>
    <h1>简并与非简并微扰 · 四题详解</h1>
    <p class="sub">两道理综微扰、两道含时/参数微扰。每题按“判断类型 → 选公式 → 算矩阵元 → 对角化或积分 → 检查”展开，重点讲清楚什么时候必须对角化、什么时候只需算对角元。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="outline_qm.html">← 返回量子力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
    <div class="hero-meta">
      <span>4 题</span>
      <span>简并微扰 / 含时微扰</span>
      <span>含完整推导</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="题目快速导航">
  <div class="quicknav-in">
    <span class="qn-label">微扰作业</span>
    <a class="qlink" href="#q1">1 三维方势阱</a>
    <a class="qlink" href="#q2">2 简并态正交性</a>
    <a class="qlink" href="#q3">3 突然加砖</a>
    <a class="qlink" href="#q4">4 弹簧常数微扰</a>
  </div>
</nav>

<main class="page">
  <section class="intro panel" aria-labelledby="introTitle">
    <p class="eyebrow">Before You Start</p>
    <h2 id="introTitle">先判断：非简并、简并，还是含时？</h2>
    <div class="intro-grid">
      <div>
        <div class="mathbox">
          \[
            \text{非简并：}\quad E_n^1=\langle n|H'|n\rangle
          \]
          \[
            \text{简并：}\quad W_{ij}=\langle i|H'|j\rangle,\quad
            \det(W-E^1 I)=0
          \]
          \[
            \text{含时：}\quad
            c_f^{(1)}(T)=\frac{1}{i\hbar}\int_0^T
            e^{i\omega_{fi}t}\langle f|H'|i\rangle dt
          \]
        </div>
        <p>三套公式的分工非常清楚：<b>非简并</b>只算一个对角元；<b>简并</b>必须把简并子空间里的矩阵全部写出来再对角化；<b>含时</b>则要对时间积分。</p>
      </div>
      <div>
        <div class="notation"><b>第一题：</b>三维方势阱的一级微扰。基态非简并；第一激发态三重简并，必须对角化。</div>
        <div class="notation"><b>第二题：</b>简并微扰中“好”的零级波函数为什么正交、为什么微扰矩阵元为零。</div>
        <div class="notation"><b>第三题：</b>一维无限深势阱，突然加一块“砖”，再突然撤掉；用含时一阶微扰。</div>
        <div class="notation"><b>第四题：</b>弹簧常数从 \(k\) 变成 \((1+\varepsilon)k\)，先精确展开，再与一阶微扰比较。</div>
      </div>
    </div>
  </section>

  __CARD1__
  __CARD2__
  __CARD3__
  __CARD4__
</main>

<footer class="foot">
  <span>量子力学 · 简并与非简并微扰 4 题详解</span>
  <span><a href="outline_qm.html">返回量子力学提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
</body>
</html>
'''

cards = {}

cards[1] = card(
    "1", "三维无限深方势阱的 δ 函数微扰", "简并微扰",
    r'''<p>三维无限深方势阱：</p>
    \[
      V(x,y,z)=
      \begin{cases}
        0,&0\lt x\lt a,\ 0\lt y\lt a,\ 0\lt z\lt a,\\
        \infty,&\text{其他地方}.
      \end{cases}
    \]
    <p>在 \((a/4,a/3,3a/4)\) 处引入</p>
    \[
      H'=a^3V_0\delta(x-a/4)\delta(y-a/3)\delta(z-3a/4).
    \]
    <p>求基态和第一激发态（三重简并）能量的一级修正。</p>''',
    r'''基态非简并，直接用 \(E^1=\langle ψ|H'|ψ\rangle\)。第一激发态有三重简并，必须把三个简并态之间的 \(3\times3\) 矩阵 \(W_{ij}=\langle i|H'|j\rangle\) 全部算出来，再对角化；不能只看三个对角元。''',
    [
        ("写出无微扰波函数和能量", r'''<p>\[
          ψ_{n_xn_yn_z}
          =\left(\frac2a\right)^{3/2}
          \sin\frac{n_x\pi x}{a}
          \sin\frac{n_y\pi y}{a}
          \sin\frac{n_z\pi z}{a},
        \]
        \[
          E_{n_xn_yn_z}
          =\frac{\pi^2\hbar^2}{2ma^2}
          (n_x^2+n_y^2+n_z^2).
        \]</p>
        <p>基态：\((111)\)；第一激发态：\((211),(121),(112)\)，三重简并。</p>'''),
        ("基态一级修正", r'''<p>\[
          E_{111}^1
          =\langle111|H'|111\rangle
          =a^3V_0|\psi_{111}(a/4,a/3,3a/4)|^2.
        \]</p>
        <p>在这一点：</p>
        \[
          \sin\frac{\pi}{4}=\frac{\sqrt2}{2},\quad
          \sin\frac{\pi}{3}=\frac{\sqrt3}{2},\quad
          \sin\frac{3\pi}{4}=\frac{\sqrt2}{2}.
        \]</p>
        \[
          \psi_{111}=\left(\frac2a\right)^{3/2}
          \frac{\sqrt3}{4},
          \qquad
          |\psi_{111}|^2=\frac{3}{2a^3}.
        \]</p>
        \[
          \boxed{E_{111}^1=\frac32V_0}.
        \]'''),
        ("第一激发态的三个波函数在微扰点的值", r'''<p>令公共因子 \(K=(2/a)^{3/2}\)。在 \((a/4,a/3,3a/4)\)：</p>
        \[
          \psi_{211}=K\cdot1\cdot\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}
          =K\frac{\sqrt6}{4},
        \]
        \[
          \psi_{121}=K\cdot\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}
          =K\frac{\sqrt3}{4},
        \]
        \[
          \psi_{112}=K\cdot\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}\cdot(-1)
          =-K\frac{\sqrt6}{4}.
        \]</p>
        <p>三个值都不为零，所以非对角矩阵元一般也不为零。</p>'''),
        ("写出 \(3\\times3\) 微扰矩阵", r'''<p>因为 \(H'\) 是 δ 函数，矩阵元为</p>
        \[
          W_{ij}=a^3V_0\,\psi_i^*(r_0)\psi_j(r_0).
        \]
        <p>代入上面的三个值，得到</p>
        \[
          W=V_0
          \begin{pmatrix}
            3 & \frac{3\sqrt2}{2} & -3\\
            \frac{3\sqrt2}{2} & \frac32 & -\frac{3\sqrt2}{2}\\
            -3 & -\frac{3\sqrt2}{2} & 3
          \end{pmatrix}.
        \]</p>
        <p>这是一个秩 1 矩阵，可以写成</p>
        \[
          W=\frac{15}{2}V_0\,|u\rangle\langle u|,
          \qquad
          |u\rangle=\frac{1}{\sqrt{15}}
          \begin{pmatrix}\sqrt6\\ \sqrt3\\ -\sqrt6\end{pmatrix}.
        \]'''),
        ("对角化", r'''<p>秩 1 矩阵只有一个非零本征值，等于它的迹：</p>
        \[
          \operatorname{tr}W
          =3V_0+\frac32V_0+3V_0
          =\frac{15}{2}V_0.
        \]</p>
        <p>因此本征值为</p>
        \[
          \boxed{E^1=0,\ 0,\ \frac{15}{2}V_0}.
        \]</p>
        <p>对应三个一级修正：两个态仍为零修正，一个态抬高 \(\frac{15}{2}V_0\)。</p>'''),
    ],
    r'''\[
      \boxed{E_{111}^1=\frac32V_0}
    \]
    \[
      \boxed{
      E_{\text{第一激发}}^1
      =0,\ 0,\ \frac{15}{2}V_0
      }
    \]
    <p>第一激发态的三重简并在微扰后被部分解除：二重仍简并，另一条能级抬高。</p>''',
    r'''<p>最容易犯的错误是只算三个对角元 \(3V_0,1.5V_0,3V_0\)，然后直接说三个修正就是这三个数。δ 势在一点取值，三个波函数在该点都不为零，所以非对角元不为零，必须对角化。</p>
    <p>另一个检查：矩阵的迹 \(15V_0/2\) 应等于三个本征值之和；秩 1 矩阵有两个零本征值，是合理的。</p>''',
)

cards[2] = card(
    "2", "简并微扰中“好”的零级波函数", "简并微扰",
    r'''<p>假设两个“好”的无微扰零级波函数为</p>
    \[
      ψ_\pm^0=\alpha_\pm ψ_a^0+\beta_\pm ψ_b^0,
    \]
    <p>其中 \(\alpha_\pm,\beta_\pm\) 由</p>
    \[
      \alpha W_{ba}+\beta W_{bb}=\beta E^1,
      \qquad
      W_{ij}=\langle ψ_i^0|H'|ψ_j^0\rangle
    \]
    <p>决定（并满足归一化）。证明：</p>
    <p>a. \(ψ_\pm^0\) 是正交的。</p>
    <p>b. \(\langle ψ_+^0|H'|ψ_-^0\rangle=0\)。</p>''',
    r'''把两个系数看成矩阵 \(W\) 的本征矢。题目只写了第二个分量方程；完整的本征方程是 \(W\binom{\alpha}{\beta}=E^1\binom{\alpha}{\beta}\)，还要配合 \(W\) 是厄密矩阵。''',
    [
        ("写完整的本征方程", r'''<p>令</p>
        \[
          W=
          \begin{pmatrix}
            W_{aa}&W_{ab}\\
            W_{ba}&W_{bb}
          \end{pmatrix},
          \qquad
          v_\pm=\binom{\alpha_\pm}{\beta_\pm}.
        \]</p>
        <p>则 \(v_\pm\) 满足</p>
        \[
          Wv_\pm=E_\pm^1v_\pm.
        \]</p>
        <p>题目给出的只是第二个分量方程；第一个分量方程是</p>
        \[
          W_{aa}\alpha+W_{ab}\beta=E^1\alpha.
        \]</p>'''),
        ("利用 \(W\) 的厄密性", r'''<p>因为 \(H'\) 是厄密算符，</p>
        \[
          W_{ij}=\langle ψ_i|H'|ψ_j\rangle
          \quad\Longrightarrow\quad
          W_{ji}=W_{ij}^*.
        \]</p>
        <p>所以 \(W=W^\dagger\)，本征值 \(E_\pm^1\) 为实数。</p>'''),
        ("证明 a：正交性", r'''<p>计算</p>
        \[
          E_+\langle v_+|v_-\rangle
          =\langle Wv_+|v_-\rangle
          =\langle v_+|Wv_-\rangle
          =E_-\langle v_+|v_-\rangle.
        \]</p>
        <p>中间一步用了 \(W^\dagger=W\)。因此</p>
        \[
          (E_+-E_-)\langle v_+|v_-\rangle=0.
        \]</p>
        <p>如果 \(E_+\neq E_-\)，立即得到 \(\langle v_+|v_-\rangle=0\)。如果两个本征值相等，可以在同一个本征子空间里重新选一组正交基；“好”的零级波函数可以取成这一组。</p>'''),
        ("证明 b：微扰矩阵元为零", r'''<p>\[
          \langle ψ_+^0|H'|ψ_-^0\rangle
          =v_+^\dagger Wv_-
          =E_-^1v_+^\dagger v_-
          =0.
        \]</p>
        <p>最后一步用了 a 的正交性。因此 \(H'\) 在两个“好”态之间没有矩阵元，一阶简并微扰矩阵已经对角化。</p>'''),
    ],
    r'''\[
      \boxed{\langle ψ_+^0|ψ_-^0\rangle=0}
    \]
    \[
      \boxed{\langle ψ_+^0|H'|ψ_-^0\rangle=0}
    \]''',
    r'''<p>题目只写了一条分量方程，不要因此以为只有一个方程；完整的本征方程包含两个分量。</p>
    <p>若两个本征值严格相等，<b>不能</b>由上面的推导直接断言任意两个本征矢正交；要说明可以在这个简并子空间里选一组正交基。通常“好”的零级波函数就是这样选的。</p>''',
)

cards[3] = card(
    "3", "一维势阱中突然放入“砖”", "含时微扰",
    r'''<p>一维无限深方势阱中质量为 \(m\) 的粒子，开始时处于基态。\(t=0\) 时把一块“砖”放入势阱，势变成</p>
    \[
      V(x)=
      \begin{cases}
        V_0,&0\le x\le a/2,\\
        0,&a/2\le x\le a,\\
        \infty,&\text{其他地方}.
      \end{cases}
    \]
    <p>经过时间 \(T\) 后，砖被移走，测量粒子的能量。求得到 \(E_2\) 的概率（一级微扰理论）。</p>''',
    r'''这是“恒定微扰从 \(0\) 持续到 \(T\)”的含时一阶问题。先算空间矩阵元 \(V_{21}=\langle2|V_{\rm brick}|1\rangle\)，再对时间积分得到跃迁振幅，最后取模平方。''',
    [
        ("写无微扰态和能量", r'''<p>\[
          ψ_n(x)=\sqrt{\frac2a}\sin\frac{n\pi x}{a},
          \qquad
          E_n=\frac{n^2\pi^2\hbar^2}{2ma^2}.
        \]</p>
        <p>初态 \(n=1\)，末态 \(n=2\)。跃迁角频率：</p>
        \[
          \omega_{21}=\frac{E_2-E_1}{\hbar}
          =\frac{3\pi^2\hbar}{2ma^2}.
        \]'''),
        ("算空间矩阵元", r'''<p>砖的势为 \(V_0\) 只在 \(0\le x\le a/2\)：</p>
        \[
          V_{21}
          =\int_0^{a/2}ψ_2^*(x)V_0ψ_1(x)dx
        \]
        \[
          =V_0\frac2a\int_0^{a/2}
          \sin\frac{2\pi x}{a}\sin\frac{\pi x}{a}dx.
        \]</p>
        <p>用积化和差：</p>
        \[
          \sin2θ\sinθ=\frac12(\cosθ-\cos3θ).
        \]</p>
        <p>积分得</p>
        \[
          \int_0^{a/2}\sin\frac{2\pi x}{a}\sin\frac{\pi x}{a}dx
          =\frac{2a}{3\pi}.
        \]</p>
        <p>因此</p>
        \[
          \boxed{V_{21}=\frac{4V_0}{3\pi}}.
        \]'''),
        ("写一阶含时振幅", r'''<p>恒定微扰下：</p>
        \[
          c_2^{(1)}(T)
          =\frac{1}{i\hbar}\int_0^T
          e^{i\omega_{21}t}V_{21}dt
        \]
        \[
          =\frac{V_{21}}{i\hbar}
          \frac{e^{i\omega_{21}T}-1}{i\omega_{21}}.
        \]</p>'''),
        ("取模平方", r'''<p>\[
          P_{1\to2}
          =\left|c_2^{(1)}(T)\right|^2
          =\frac{|V_{21}|^2}{\hbar^2\omega_{21}^2}
          \left|e^{i\omega_{21}T}-1\right|^2.
        \]</p>
        \[
          \left|e^{i\theta}-1\right|^2
          =4\sin^2\frac{\theta}{2}.
        \]</p>
        <p>所以</p>
        \[
          \boxed{
          P_{1\to2}
          =\frac{4|V_{21}|^2}{\hbar^2\omega_{21}^2}
          \sin^2\frac{\omega_{21}T}{2}
          }
        \]'''),
        ("代入具体数值", r'''<p>代入 \(V_{21}=4V_0/(3\pi)\)：</p>
        \[
          P_{1\to2}
          =\frac{64V_0^2}{9\pi^2\hbar^2\omega_{21}^2}
          \sin^2\frac{\omega_{21}T}{2}.
        \]</p>
        <p>再用 \(\omega_{21}=3\pi^2\hbar/(2ma^2)\)：</p>
        \[
          \boxed{
          P_{1\to2}
          =\frac{256m^2a^4V_0^2}{81\pi^6\hbar^4}
          \sin^2\left(
          \frac{3\pi^2\hbar T}{4ma^2}
          \right)
          }
        \]</p>'''),
    ],
    r'''\[
      \boxed{
      P_{1\to2}
      =\frac{64V_0^2}{9\pi^2\hbar^2\omega_{21}^2}
      \sin^2\frac{\omega_{21}T}{2}
      }
    \]
    \[
      \boxed{
      P_{1\to2}
      =\frac{256m^2a^4V_0^2}{81\pi^6\hbar^4}
      \sin^2\left(\frac{3\pi^2\hbar T}{4ma^2}\right)
      }
    \]''',
    r'''<p>不要把 \(V_{21}\) 算成整个区间 \(0\) 到 \(a\) 的积分；砖只占左半边 \(0\) 到 \(a/2\)。</p>
    <p>时间积分得到的是 \(\sin^2(\omega_{21}T/2)\)，不是 \(\sin^2(\omega_{21}T)\)。另外这是<b>一级</b>微扰，要求 \(V_0\) 相对 \(E_1\) 足够小；题目给 \(V_0\le E_1\)，但仍要注意一级近似的适用范围。</p>''',
)

cards[4] = card(
    "4", "弹簧常数变化：精确解与一阶微扰", "参数微扰",
    r'''<p>谐振子 \(V(x)=\frac12kx^2\)，能级为</p>
    \[
      E_n=\left(n+\frac12\right)\hbar\omega,
      \qquad
      \omega=\sqrt{\frac km}.
    \]
    <p>现在弹簧常数稍大：\(k\to(1+\varepsilon)k\)。</p>
    <p>a. 求此时能量的精确值，并将结果展开为 \(\varepsilon\) 的幂级数到第二阶。</p>
    <p>b. 利用 \(E_n^1=\langle ψ_n^0|H'|ψ_n^0\rangle\) 计算能量的一级修正；\(H'\) 是什么？</p>''',
    r'''精确解只需把 \(k\) 换成 \((1+\varepsilon)k\)。微扰论则把多出来的部分看成 \(H'=\frac12\varepsilon kx^2\)，用谐振子的 \(\langle x^2\rangle_n\)。''',
    [
        ("a. 精确解", r'''<p>新频率：</p>
        \[
          \omega'=\sqrt{\frac{(1+\varepsilon)k}{m}}
          =\omega\sqrt{1+\varepsilon}.
        \]</p>
        <p>新能级：</p>
        \[
          \boxed{
          E_n'=\left(n+\frac12\right)\hbar\omega\sqrt{1+\varepsilon}
          }
        \]</p>'''),
        ("展开到二阶", r'''<p>用</p>
        \[
          \sqrt{1+\varepsilon}
          =1+\frac12\varepsilon-\frac18\varepsilon^2+\cdots
        \]</p>
        <p>所以</p>
        \[
          \boxed{
          E_n'=E_n^0+\frac12\varepsilon E_n^0
          -\frac18\varepsilon^2E_n^0+\cdots
          }
        \]</p>
        <p>其中 \(E_n^0=(n+\frac12)\hbar\omega\)。</p>'''),
        ("b. 写微扰哈密顿量", r'''<p>\[
          \frac12(1+\varepsilon)kx^2
          =\frac12kx^2+\frac12\varepsilon kx^2.
        \]</p>
        <p>所以</p>
        \[
          \boxed{H'=\frac12\varepsilon kx^2
          =\frac12\varepsilon m\omega^2x^2}
        \]'''),
        ("算一阶修正", r'''<p>谐振子：</p>
        \[
          \langle x^2\rangle_n
          =\left(n+\frac12\right)\frac{\hbar}{m\omega}.
        \]</p>
        <p>因此</p>
        \[
          E_n^1
          =\frac12\varepsilon k\langle x^2\rangle_n
          =\frac12\varepsilon
          \left(n+\frac12\right)\hbar\omega
          =\frac12\varepsilon E_n^0.
        \]</p>
        <p>这与精确展开的一阶项完全一致。</p>'''),
        ("二阶项从哪来（可选）", r'''<p>精确展开的 \(-\frac18\varepsilon^2E_n^0\) 不是一阶微扰，而是二阶微扰。用 \(x^2\) 连接 \(n\to n\pm2\) 的矩阵元，可以验证二阶修正正是</p>
        \[
          E_n^2=-\frac18\varepsilon^2E_n^0.
        \]</p>
        <p>所以“精确展开到二阶”和“微扰算到二阶”一致。</p>'''),
    ],
    r'''\[
      \boxed{
      E_n'=\left(n+\frac12\right)\hbar\omega\sqrt{1+\varepsilon}
      }
    \]
    \[
      \boxed{
      E_n'=E_n^0+\frac12\varepsilon E_n^0
      -\frac18\varepsilon^2E_n^0+\cdots
      }
    \]
    \[
      \boxed{
      H'=\frac12\varepsilon kx^2,\qquad
      E_n^1=\frac12\varepsilon E_n^0
      }
    \]''',
    r'''<p>不要把 \(H'\) 写成 \(\frac12\varepsilon k\) 或 \(\frac12\varepsilon x^2\)；量纲必须是能量，所以是 \(\frac12\varepsilon kx^2\)。</p>
    <p>“精确展开到第二阶”与“一阶微扰”不是同一个东西：精确展开的 \(\varepsilon^2\) 项对应二阶微扰；题目 b 只要一阶。</p>''',
)

body = body.replace("__CARD1__", cards[1]).replace("__CARD2__", cards[2]).replace("__CARD3__", cards[3]).replace("__CARD4__", cards[4])

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 · 简并/非简并微扰 4 题详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学微扰作业 4 题详解：三维方势阱 δ 微扰、简并态正交性、突然加砖的含时跃迁、谐振子弹簧常数微扰。">',
    prefix, count=1, flags=re.S,
)
extra_css = r"""
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
"""
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
